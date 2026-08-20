import time
import numpy as np
from PIL import Image
import streamlit as st

# Ukuran input sesuai flowchart: 224 x 224
IMG_SIZE = (224, 224)

# Label kelas jerawat (5 kelas)
CLASS_LABELS = ["Blackhead", "Cyst", "Papule", "Pustule", "Whitehead"]


@st.cache_resource
def load_models():
    """
    Memuat kedua model Keras (MobileNetV3 dan ResNet50).
    Model didownload dari Hugging Face Hub saat pertama kali,
    kemudian di-cache agar tidak perlu download ulang.
    """
    import tensorflow as tf
    from huggingface_hub import hf_hub_download

    HF_REPO = "FarhanRB/acnevision-models"

    mobilenet_path = hf_hub_download(
        repo_id=HF_REPO, filename="best_mobilenet.keras"
    )
    resnet_path = hf_hub_download(
        repo_id=HF_REPO, filename="best_resnet.keras"
    )

    mobilenet_model = tf.keras.models.load_model(mobilenet_path)
    resnet_model = tf.keras.models.load_model(resnet_path)
    return mobilenet_model, resnet_model


def preprocess_image(image: Image.Image) -> np.ndarray:
    """
    Pra-pemrosesan citra sesuai data training:
    1. Resize ke 224x224
    2. Konversi ke array numpy float32
    3. TANPA normalisasi /255 — model ditraining dengan raw pixels [0-255]
       (MobileNetV3 punya Rescaling bawaan, ResNet50 sudah adapt saat fine-tuning)
    4. Expand dims untuk batch dimension
    """
    image = image.convert("RGB")
    image = image.resize(IMG_SIZE)
    img_array = np.array(image, dtype=np.float32)
    img_array = np.expand_dims(img_array, axis=0)
    return img_array


def predict_with_model(model, img_array: np.ndarray):
    """
    Menjalankan inferensi pada model dan menghitung waktu inferensi.
    Mengembalikan:
        - predicted_class: nama kelas dengan probabilitas tertinggi
        - confidence: probabilitas tertinggi (%)
        - all_probabilities: dict probabilitas semua kelas
        - inference_time_ms: waktu inferensi dalam milidetik
    """
    start_time = time.time()
    predictions = model.predict(img_array, verbose=0)
    end_time = time.time()

    inference_time_ms = (end_time - start_time) * 1000

    probabilities = predictions[0]
    predicted_index = np.argmax(probabilities)
    predicted_class = CLASS_LABELS[predicted_index]
    confidence = float(probabilities[predicted_index]) * 100

    all_probabilities = {
        CLASS_LABELS[i]: float(probabilities[i]) * 100
        for i in range(len(CLASS_LABELS))
    }

    return predicted_class, confidence, all_probabilities, inference_time_ms


def run_dual_inference(image: Image.Image):
    """
    Menjalankan inferensi pada kedua model (MobileNetV3 dan ResNet50)
    secara berurutan sesuai flowchart, dan mengembalikan hasil keduanya.
    """
    mobilenet_model, resnet_model = load_models()
    img_array = preprocess_image(image)

    # Inferensi MobileNetV3 dulu, lalu ResNet50 (sesuai flowchart)
    mob_class, mob_conf, mob_probs, mob_time = predict_with_model(
        mobilenet_model, img_array
    )
    res_class, res_conf, res_probs, res_time = predict_with_model(
        resnet_model, img_array
    )

    results = {
        "mobilenet": {
            "predicted_class": mob_class,
            "confidence": mob_conf,
            "probabilities": mob_probs,
            "inference_time_ms": mob_time,
        },
        "resnet": {
            "predicted_class": res_class,
            "confidence": res_conf,
            "probabilities": res_probs,
            "inference_time_ms": res_time,
        },
    }
    return results


def generate_summary(results: dict) -> str:
    """
    Menghasilkan teks kesimpulan berdasarkan hasil prediksi kedua model.
    """
    mob = results["mobilenet"]
    res = results["resnet"]

    if mob["predicted_class"] == res["predicted_class"]:
        summary = (
            f"✅ **Kedua model sepakat!** Jenis jerawat yang terdeteksi adalah "
            f"**{mob['predicted_class']}**.\n\n"
            f"- **MobileNetV3** memprediksi dengan tingkat kepercayaan "
            f"**{mob['confidence']:.1f}%** dalam waktu **{mob['inference_time_ms']:.1f} ms**.\n"
            f"- **ResNet50** memprediksi dengan tingkat kepercayaan "
            f"**{res['confidence']:.1f}%** dalam waktu **{res['inference_time_ms']:.1f} ms**.\n\n"
        )
        if mob["confidence"] > res["confidence"]:
            summary += (
                f"📊 Model **MobileNetV3** memiliki tingkat kepercayaan lebih tinggi "
                f"untuk prediksi ini."
            )
        elif res["confidence"] > mob["confidence"]:
            summary += (
                f"📊 Model **ResNet50** memiliki tingkat kepercayaan lebih tinggi "
                f"untuk prediksi ini."
            )
        else:
            summary += "📊 Kedua model memiliki tingkat kepercayaan yang sama."
    else:
        summary = (
            f"⚠️ **Kedua model memberikan hasil berbeda:**\n\n"
            f"- **MobileNetV3** mendeteksi **{mob['predicted_class']}** "
            f"dengan kepercayaan **{mob['confidence']:.1f}%** "
            f"(waktu: **{mob['inference_time_ms']:.1f} ms**).\n"
            f"- **ResNet50** mendeteksi **{res['predicted_class']}** "
            f"dengan kepercayaan **{res['confidence']:.1f}%** "
            f"(waktu: **{res['inference_time_ms']:.1f} ms**).\n\n"
        )
        # Rekomendasi berdasarkan confidence tertinggi
        if mob["confidence"] > res["confidence"]:
            summary += (
                f"💡 **Rekomendasi:** Berdasarkan tingkat kepercayaan yang lebih tinggi, "
                f"kemungkinan besar jenis jerawat Anda adalah **{mob['predicted_class']}** "
                f"(MobileNetV3: {mob['confidence']:.1f}%)."
            )
        else:
            summary += (
                f"💡 **Rekomendasi:** Berdasarkan tingkat kepercayaan yang lebih tinggi, "
                f"kemungkinan besar jenis jerawat Anda adalah **{res['predicted_class']}** "
                f"(ResNet50: {res['confidence']:.1f}%)."
            )

    return summary

import os

MODEL_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "ml", "saved_model", "forgery_model.h5")

_model = None
_tried_loading = False


def _get_model():
    global _model, _tried_loading
    if _tried_loading:
        return _model

    _tried_loading = True
    if not os.path.exists(MODEL_PATH):
        return None

    try:
        from tensorflow.keras.models import load_model
        _model = load_model(MODEL_PATH)
    except Exception:
        _model = None

    return _model


def predict_forgery_score(ela_image_path: str):
    """
    Returns a 0-1 score from the trained CNN, or None if no model has been
    trained yet. Until someone trains one (see backend/ml/train_model.py),
    the verdict is built purely from ELA + metadata + OCR, which already
    works without any dataset.
    """
    model = _get_model()
    if model is None:
        return None

    import numpy as np
    from PIL import Image

    img = Image.open(ela_image_path).convert("RGB").resize((224, 224))
    arr = np.asarray(img).astype("float32") / 255.0
    arr = np.expand_dims(arr, axis=0)

    pred = model.predict(arr, verbose=0)
    return float(pred[0][0])

import cv2
import numpy as np

from lime import lime_image
from skimage.segmentation import mark_boundaries, slic


def score_to_probability(score, threshold):
    temperature = max(float(threshold), 1.0)
    probability = 1.0 / (
        1.0 + np.exp(-(score - threshold) / temperature)
    )
    return float(np.clip(probability, 0.001, 0.999))


def create_product_mask(image_rgb):
    gray = cv2.cvtColor(image_rgb, cv2.COLOR_RGB2GRAY)
    mask = (gray < 245).astype(np.uint8) * 255
    kernel = np.ones((7, 7), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    contours, _ = cv2.findContours(
        mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )
    product_mask = np.zeros_like(mask)
    if contours:
        biggest = max(contours, key=cv2.contourArea)
        cv2.drawContours(product_mask, [biggest], -1, 255, -1)
    return product_mask > 0


def explain_with_lime(model, device, image_bgr, threshold, num_samples=50):
    from patchcore_inference import analyze_product

    image_rgb = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2RGB)
    product_mask = create_product_mask(image_rgb)
    segments = slic(
        image_rgb, n_segments=80, compactness=12, sigma=1, start_label=0
    )

    product_pixels = image_rgb[product_mask]
    hide_color = (
        np.mean(product_pixels, axis=0).astype(np.uint8)
        if len(product_pixels) > 0
        else np.array([128, 128, 128], dtype=np.uint8)
    )

    def predict_fn(images):
        predictions = []
        for image_rgb_item in images:
            image_bgr_item = cv2.cvtColor(
                image_rgb_item.astype(np.uint8), cv2.COLOR_RGB2BGR
            )
            result = analyze_product(
                model=model, device=device, bgr_image=image_bgr_item,
                threshold=threshold
            )
            p_anomaly = score_to_probability(result["score"], threshold)
            predictions.append([1.0 - p_anomaly, p_anomaly])
        return np.asarray(predictions, dtype=np.float32)

    explanation = lime_image.LimeImageExplainer().explain_instance(
        image_rgb.astype(np.uint8), predict_fn,
        segmentation_fn=lambda image: segments,
        top_labels=2, hide_color=hide_color,
        num_samples=num_samples, random_seed=42
    )

    lime_result, lime_mask = explanation.get_image_and_mask(
        label=1, positive_only=True, num_features=8, hide_rest=False
    )

    contributions = []
    for superpixel_id, contribution in explanation.local_exp[1]:
        if contribution <= 0:
            continue
        region = segments == superpixel_id
        if not np.any(region) or np.mean(product_mask[region]) < 0.5:
            continue
        y_indices, x_indices = np.where(region)
        contributions.append({
            "superpixel_id": int(superpixel_id),
            "contribution": float(contribution),
            "bbox": [
                int(x_indices.min()), int(y_indices.min()),
                int(x_indices.max() - x_indices.min()),
                int(y_indices.max() - y_indices.min())
            ],
            "effect": "augmente l'anomalie"
        })

    contributions.sort(
        key=lambda item: item["contribution"], reverse=True
    )
    display_mask = lime_mask.copy()
    display_mask[~product_mask] = 0

    return {
        "lime_overlay": mark_boundaries(
    lime_result / 255.0,
    display_mask,
    color=(1, 0, 0),
    mode="thick"
),
        "lime_mask": lime_mask,
        "contributions": contributions[:8],
    }

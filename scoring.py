def calculate_focus_score(blink_ratio, gaze_direction):
    # Map the blink ratio to a score using these thresholds.
    BLINK_THRESHOLD_LOW = 0.20
    BLINK_THRESHOLD_HIGH = 0.30

    if blink_ratio < BLINK_THRESHOLD_LOW:
        blink_score = 0
    elif blink_ratio > BLINK_THRESHOLD_HIGH:
        blink_score = 10
    else:
        blink_score = 5

    if gaze_direction == "CENTER":
        gaze_score = 10
    else:
        gaze_score = 0

    score = int((blink_score + gaze_score) / 2)

    distracted = score < 6

    return score, distracted
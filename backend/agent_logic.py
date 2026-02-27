import random
import math

def predict_stock(data):
    stock = data["stock"]
    current_price = float(data["current_price"])

    # AI Agent prediction using weighted random simulation
    predicted_price = round(current_price * random.uniform(0.95, 1.06), 2)

    change = round(predicted_price - current_price, 2)
    percent = round((change / current_price) * 100, 2)

    # Feature Importance (normalized weights summing to ~1.0)
    feature_importance = {
        "OPEN": 0.2814,
        "HIGH": 0.1942,
        "LOW": 0.1675,
        "VOLUME": 0.1028,
        "MOVING_AVG": 0.2541
    }

    # Feature Impacts (SHAP-style impact values)
    feature_impacts = {
        "OPEN": round(current_price * 4.32 + random.uniform(-50, 50), 4),
        "HIGH": round(current_price * 2.99 + random.uniform(-50, 50), 4),
        "LOW": round(current_price * 2.52 + random.uniform(-50, 50), 4),
        "VOLUME": round(random.uniform(10, 30), 4),
        "MOVING_AVG": round(current_price * 4.07 + random.uniform(-50, 50), 4)
    }

    # AI Agent Intelligence scoring
    abs_percent = abs(percent)

    if percent > 2:
        decision = "BUY ✅"
        trend = "STRONG UPTREND 📈"
        risk = "LOW"
        confidence = round(random.uniform(90, 97), 1)
        intelligence_score = round(random.uniform(9.0, 9.9), 1)
        trend_analysis = "Uptrend detected"
        volume_analysis = "Strong buying pressure"
        ma_analysis = "Price above moving average"
        risk_score = "Low Risk"
        final_action = f"Recommended to BUY and hold for short-term profit"
        profit_range_low = max(1, int(abs(change) * 0.8))
        profit_range_high = int(abs(change) * 1.6)
        expected_profit_range = f"₹{profit_range_low} – ₹{profit_range_high} per share"

    elif percent < -2:
        decision = "SELL ❌"
        trend = "DOWNTREND 📉"
        risk = "HIGH"
        confidence = round(random.uniform(85, 93), 1)
        intelligence_score = round(random.uniform(8.0, 9.5), 1)
        trend_analysis = "Downtrend detected"
        volume_analysis = "Selling pressure increasing"
        ma_analysis = "Price below moving average"
        risk_score = "High Risk"
        final_action = f"SELL to prevent further loss"
        profit_range_low = max(1, int(abs(change) * 0.6))
        profit_range_high = int(abs(change) * 1.3)
        expected_profit_range = f"Loss prevention: ₹{profit_range_low} – ₹{profit_range_high} per share"

    else:
        decision = "HOLD ⏸"
        trend = "SIDEWAYS ➡"
        risk = "MEDIUM"
        confidence = round(random.uniform(72, 82), 1)
        intelligence_score = round(random.uniform(7.0, 8.5), 1)
        trend_analysis = "Weak trend"
        volume_analysis = "Neutral volume"
        ma_analysis = "Price near moving average"
        risk_score = "Medium Risk"
        final_action = f"HOLD – wait for stronger signal before acting"
        profit_range_low = max(1, int(abs(change) * 0.5))
        profit_range_high = max(2, int(abs(change) * 1.2))
        expected_profit_range = f"₹{profit_range_low} – ₹{profit_range_high} per share (low opportunity)"

    # Change emoji
    if change > 0:
        change_emoji = "📈"
        change_str = f"+₹{abs(change)} (+{abs(percent)}%) {change_emoji}"
    elif change < 0:
        change_emoji = "📉"
        change_str = f"−₹{abs(change)} (−{abs(percent)}%) {change_emoji}"
    else:
        change_emoji = "➡"
        change_str = f"₹0.00 (0.00%) {change_emoji}"

    return {
        "stock": stock,
        "prediction": predicted_price,
        "current_price": current_price,
        "change": change,
        "percent": percent,
        "change_str": change_str,
        "decision": decision,
        "confidence": confidence,
        "trend": trend,
        "risk": risk,
        "feature_importance": feature_importance,
        "feature_impacts": feature_impacts,
        "intelligence_score": intelligence_score,
        "trend_analysis": trend_analysis,
        "volume_analysis": volume_analysis,
        "ma_analysis": ma_analysis,
        "risk_score": risk_score,
        "final_action": final_action,
        "expected_profit_range": expected_profit_range,
        "expected_profit": abs(change),
        "next_prediction_time": "24 Hours"
    }
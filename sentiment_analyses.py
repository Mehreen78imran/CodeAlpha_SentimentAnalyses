import os
import pandas as pd
import matplotlib.pyplot as plt

# =========================================================
# CONFIG
# =========================================================
INPUT_FILE = "reviews.csv"
OUTPUT_FILE = "analyzed_reviews.csv"
SUMMARY_FILE = "sentiment_summary.txt"
CHART_FILE = "sentiment_distribution.png"

# =========================================================
# SAMPLE DATASET
# =========================================================
def create_sample_dataset():
    sample_reviews = [
        ["This product is amazing and very useful."],
        ["I love the quality and design."],
        ["The service was okay, not too bad."],
        ["Very disappointing experience."],
        ["The product is terrible and a waste of money."],
        ["I am satisfied with the purchase."],
        ["Average quality, delivery was late."],
        ["Excellent performance and fantastic support!"],
        ["Not worth the price."],
        ["The packaging was good and the product is nice."],
        ["The laptop works perfectly and I am happy with it."],
        ["Battery life is poor and performance is slow."],
        ["The item is decent for the price."],
        ["I had a bad experience with customer support."],
        ["Absolutely loved it, highly recommended!"]
    ]

    df = pd.DataFrame(sample_reviews, columns=["Review"])
    df.to_csv(INPUT_FILE, index=False, encoding="utf-8")
    print(f"Sample dataset created: {INPUT_FILE}")

# =========================================================
# LOAD DATA
# =========================================================
def load_data():
    if not os.path.exists(INPUT_FILE):
        print(f"{INPUT_FILE} not found. Creating sample dataset...")
        create_sample_dataset()

    df = pd.read_csv(INPUT_FILE)

    if "Review" not in df.columns:
        raise ValueError("CSV file must contain a 'Review' column.")

    df = df[["Review"]].copy()
    df["Review"] = df["Review"].astype(str).str.strip()
    df = df[df["Review"] != ""]
    df = df[df["Review"].str.lower() != "nan"]
    df = df.drop_duplicates().reset_index(drop=True)

    return df

# =========================================================
# SIMPLE SENTIMENT LOGIC
# =========================================================
positive_words = {
    "amazing", "good", "great", "excellent", "love", "loved", "fantastic",
    "happy", "nice", "perfect", "best", "satisfied", "recommended", "useful"
}

negative_words = {
    "bad", "terrible", "poor", "waste", "disappointing", "slow", "late",
    "worst", "hate", "awful", "problem", "not worth", "negative"
}

def analyze_review(review):
    review_lower = review.lower()

    pos_count = 0
    neg_count = 0

    # Check phrase-based negative first
    if "not worth" in review_lower:
        neg_count += 1

    words = review_lower.replace(".", "").replace(",", "").replace("!", "").replace("?", "").split()

    for word in words:
        if word in positive_words:
            pos_count += 1
        if word in negative_words:
            neg_count += 1

    score = pos_count - neg_count

    if score > 0:
        sentiment = "Positive"
    elif score < 0:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    return score, sentiment

# =========================================================
# ANALYZE DATASET
# =========================================================
def analyze_sentiments(df):
    scores = []
    labels = []

    for review in df["Review"]:
        score, label = analyze_review(review)
        scores.append(score)
        labels.append(label)

    df["Sentiment_Score"] = scores
    df["Sentiment"] = labels
    return df

# =========================================================
# SAVE CSV
# =========================================================
def save_output(df):
    df.to_csv(OUTPUT_FILE, index=False, encoding="utf-8")
    print(f"Analyzed reviews saved: {OUTPUT_FILE}")

# =========================================================
# SAVE SUMMARY
# =========================================================
def save_summary(df):
    sentiment_counts = df["Sentiment"].value_counts()

    positive_count = sentiment_counts.get("Positive", 0)
    negative_count = sentiment_counts.get("Negative", 0)
    neutral_count = sentiment_counts.get("Neutral", 0)
    total_reviews = len(df)

    avg_score = df["Sentiment_Score"].mean()

    most_positive = df.sort_values("Sentiment_Score", ascending=False).head(3)
    most_negative = df.sort_values("Sentiment_Score", ascending=True).head(3)

    with open(SUMMARY_FILE, "w", encoding="utf-8") as f:
        f.write("=" * 80 + "\n")
        f.write("CUSTOMER REVIEW SENTIMENT ANALYSIS REPORT\n")
        f.write("=" * 80 + "\n\n")

        f.write("1. SUMMARY\n")
        f.write("-" * 80 + "\n")
        f.write(f"Total Reviews: {total_reviews}\n")
        f.write(f"Positive Reviews: {positive_count}\n")
        f.write(f"Negative Reviews: {negative_count}\n")
        f.write(f"Neutral Reviews: {neutral_count}\n")
        f.write(f"Average Sentiment Score: {avg_score:.2f}\n\n")

        f.write("2. SENTIMENT DISTRIBUTION\n")
        f.write("-" * 80 + "\n")
        f.write(sentiment_counts.to_string() + "\n\n")

        f.write("3. MOST POSITIVE REVIEWS\n")
        f.write("-" * 80 + "\n")
        for _, row in most_positive.iterrows():
            f.write(f"Score: {row['Sentiment_Score']} | Sentiment: {row['Sentiment']}\n")
            f.write(f"Review: {row['Review']}\n\n")

        f.write("4. MOST NEGATIVE REVIEWS\n")
        f.write("-" * 80 + "\n")
        for _, row in most_negative.iterrows():
            f.write(f"Score: {row['Sentiment_Score']} | Sentiment: {row['Sentiment']}\n")
            f.write(f"Review: {row['Review']}\n\n")

    print(f"Summary report saved: {SUMMARY_FILE}")

# =========================================================
# CREATE CHART
# =========================================================
def create_chart(df):
    sentiment_counts = df["Sentiment"].value_counts()

    labels = ["Positive", "Negative", "Neutral"]
    values = [
        sentiment_counts.get("Positive", 0),
        sentiment_counts.get("Negative", 0),
        sentiment_counts.get("Neutral", 0)
    ]

    plt.figure(figsize=(8, 5))
    plt.bar(labels, values)
    plt.title("Sentiment Distribution of Customer Reviews")
    plt.xlabel("Sentiment")
    plt.ylabel("Number of Reviews")
    plt.tight_layout()
    plt.savefig(CHART_FILE)
    plt.close()

    print(f"Chart saved: {CHART_FILE}")

# =========================================================
# MAIN
# =========================================================
def main():
    print("=" * 80)
    print("CUSTOMER REVIEW SENTIMENT ANALYSIS PROJECT")
    print("=" * 80)

    try:
        df = load_data()
        print("\nDataset loaded successfully!")
        print(df.head())

        df = analyze_sentiments(df)

        print("\nSentiment Analysis Results:")
        print(df.head())

        save_output(df)
        save_summary(df)
        create_chart(df)

        print("\nProject completed successfully!")
        print("Generated files:")
        print(f"1. {INPUT_FILE}")
        print(f"2. {OUTPUT_FILE}")
        print(f"3. {SUMMARY_FILE}")
        print(f"4. {CHART_FILE}")

    except Exception as e:
        print("Error:", e)

# =========================================================
# RUN
# =========================================================
if __name__ == "__main__":
    main()
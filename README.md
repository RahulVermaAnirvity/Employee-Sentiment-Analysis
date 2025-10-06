# Employee Sentiment Analysis Report

This report summarizes the sentiment analysis performed on employee communications. The goal is to identify key trends, potential risks, and provide actionable insights to improve employee engagement and well-being.

## Key Findings

*   **Overall Sentiment:** The analysis reveals a generally positive sentiment across the organization, with $44.3\%$ of messages classified as positive and only $7.5\%$ as negative.
*   **Engagement Level:** The overall engagement level is rated as Medium.
*   **Predictive Model:** A predictive model was developed with an excellent R-squared value of $0.903$, indicating a strong ability to forecast employee sentiment. The most influential feature in the model is the average number of messages per month.
*   **Temporal Trends:** Peak communication activity occurred in April 2010, with 92 messages.

## Top Employees

### Top 3 Positive Employees

1.  [`lydia.delgado@enron.com`](c:\Users\admin\OneDrive\Desktop\sentiment-analysis\test.csv)
    *   Avg Score: 4.38 | Total Score: 105.0
    *   Positive: 125.0 | Negative: 20.0 | Messages: 284.0
2.  [`john.arnold@enron.com`](c:\Users\admin\OneDrive\Desktop\sentiment-analysis\test.csv)
    *   Avg Score: 4.08 | Total Score: 98.0
    *   Positive: 117.0 | Negative: 19.0 | Messages: 256.0
3.  [`sally.beck@enron.com`](c:\Users\admin\OneDrive\Desktop\sentiment-analysis\test.csv)
    *   Avg Score: 3.62 | Total Score: 87.0
    *   Positive: 103.0 | Negative: 16.0 | Messages: 227.0

### Top 3 Negative Employees

1.  [`rhonda.denton@enron.com`](c:\Users\admin\OneDrive\Desktop\sentiment-analysis\test.csv)
    *   Avg Score: 2.17 | Total Score: 52.0
    *   Positive: 69.0 | Negative: 17.0 | Messages: 172.0
2.  [`kayne.coulter@enron.com`](c:\Users\admin\OneDrive\Desktop\sentiment-analysis\test.csv)
    *   Avg Score: 2.58 | Total Score: 62.0
    *   Positive: 77.0 | Negative: 15.0 | Messages: 174.0
3.  [`bobette.riner@ipgdirect.com`](c:\Users\admin\OneDrive\Desktop\sentiment-analysis\test.csv)
    *   Avg Score: 3.21 | Total Score: 77.0
    *   Positive: 96.0 | Negative: 19.0 | Messages: 217.0

## Flight Risk Employees

The following employees have been flagged as potential flight risks based on a rolling 30-day window of negative messages:

1.  [`bobette.riner@ipgdirect.com`](c:\Users\admin\OneDrive\Desktop\sentiment-analysis\test.csv)
    *   Risk Period: 2010-11-02 to 2010-11-17
    *   Negative Messages: 4 in 15 days
2.  [`eric.bass@enron.com`](c:\Users\admin\OneDrive\Desktop\sentiment-analysis\test.csv)
    *   Risk Period: 2011-07-15 to 2011-08-13
    *   Negative Messages: 4 in 29 days
3.  [`john.arnold@enron.com`](c:\Users\admin\OneDrive\Desktop\sentiment-analysis\test.csv)
    *   Risk Period: 2010-01-22 to 2010-02-18
    *   Negative Messages: 4 in 27 days
4.  [`johnny.palmer@enron.com`](c:\Users\admin\OneDrive\Desktop\sentiment-analysis\test.csv)
    *   Risk Period: 2010-07-14 to 2010-08-12
    *   Negative Messages: 4 in 29 days
5.  [`kayne.coulter@enron.com`](c:\Users\admin\OneDrive\Desktop\sentiment-analysis\test.csv)
    *   Risk Period: 2011-03-17 to 2011-04-12
    *   Negative Messages: 4 in 26 days
6.  [`rhonda.denton@enron.com`](c:\Users\admin\OneDrive\Desktop\sentiment-analysis\test.csv)
    *   Risk Period: 2010-12-18 to 2011-01-01
    *   Negative Messages: 4 in 14 days
7.  [`sally.beck@enron.com`](c:\Users\admin\OneDrive\Desktop\sentiment-analysis\test.csv)
    *   Risk Period: 2010-06-16 to 2010-07-06
    *   Negative Messages: 4 in 20 days

Additionally, the following employee-month combinations were flagged based on a monthly threshold of 4+ negative messages:

1.  [`bobette.riner@ipgdirect.com`](c:\Users\admin\OneDrive\Desktop\sentiment-analysis\test.csv)
    *   Month: 2010-11
    *   Negative Messages: 5
2.  [`lydia.delgado@enron.com`](c:\Users\admin\OneDrive\Desktop\sentiment-analysis\test.csv)
    *   Month: 2011-12
    *   Negative Messages: 4

## Visualizations

### EDA Overview
[![EDA Overview](visualization/eda_overview.png)](visualization/eda_overview.png)

### Hourly Sentiment
[![Hourly Sentiment](visualization/hourly_sentiment.png)](visualization/hourly_sentiment.png)

### Monthly Scores Distribution
[![Monthly Scores Distribution](visualization/monthly_scores_distribution.png)](visualization/monthly_scores_distribution.png)

### Employee Rankings
[![Employee Rankings](visualization/employee_rankings.png)](visualization/employee_rankings.png)

### Flight Risk Analysis
[![Flight Risk Analysis](visualization/flight_risk_analysis.png)](visualization/flight_risk_analysis.png)

### Predictive Modeling Results
[![Predictive Modeling Results](visualization/predictive_modeling_results.png)](visualization/predictive_modeling_results.png)

## Recommendations

*   **Strengths:**
    *   High positive sentiment ($44.3\%$)
    *   Excellent predictive model (R² = 0.903)
    *   Low negative sentiment ($7.5\%$)
*   **Opportunities:**
    *   Reduce neutral communications ($48.2\%$)
    *   Distribute communication load
*   **Next Steps:**
    *   Implement continuous monitoring
    *   Use the model for early intervention with employees showing signs of disengagement or increased negative sentiment.

This information can be used to inform strategies for improving employee satisfaction, reducing turnover, and enhancing overall organizational performance.
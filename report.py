"""
Final Report Generator for Employee Sentiment Analysis Project
Generates a comprehensive DOCX report with all analysis findings
"""

from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import pandas as pd
from datetime import datetime
import os
from lxml import etree  # Import lxml

def set_cell_border(cell, border_size=4, color="000000"):
    """Set border for table cells"""
    # Implementation of set_cell_border (as provided in the original script)
    # This function is used to set the border properties of a table cell in a docx document.
    # It takes a cell object and optional parameters for border size and color.
    # The function modifies the cell's XML properties to define the border.

    if cell is None:
        return

    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()

    for edge in ('top', 'bottom', 'left', 'right'):
        edge_attr = 'w:' + edge  # Corrected line: added 'w:' namespace
        edge_elm = OxmlElement('w:tcBdr')
        edge_elm.set(qn('w:val'), 'single')
        edge_elm.set(qn('w:sz'), str(border_size))
        edge_elm.set(qn('w:space'), '0')
        edge_elm.set(qn('w:color'), color)

        # Directly add the sub-element to tcPr
        tcPr.append(edge_elm)

def add_table_with_borders(document, data, headers):
    """Add a table with borders to the document"""
    table = document.add_table(rows=1, cols=len(headers))
    table.style = 'Table Grid'

    # Add headers
    for i, header in enumerate(headers):
        cell = table.cell(0, i)
        cell.text = header
        set_cell_border(cell)
        cell.paragraphs[0].runs[0].bold = True

    # Add data rows
    for i, row_data in enumerate(data):
        row_cells = table.add_row().cells
        for j, cell_data in enumerate(row_data):
            cell = row_cells[j]
            cell.text = str(cell_data)
            set_cell_border(cell)

    # Apply borders to the entire table
    for row in table.rows:
        for cell in row.cells:
            set_cell_border(cell)

def add_image(document, image_path, width=6):
    """Add an image to the document"""
    try:
        document.add_picture(image_path, width=Inches(width))
    except FileNotFoundError:
        document.add_paragraph(f"Image not found: {image_path}")
    except Exception as e:
        document.add_paragraph(f"Error adding image {image_path}: {e}")


class FinalReportGenerator:
    def __init__(self, visualizations_folder="visualizations"):
        self.document = Document()
        self.set_document_styles()
        self.visualizations_folder = visualizations_folder

    def set_document_styles(self):
        """Set consistent document styles"""
        style = self.document.styles['Normal']
        font = style.font
        font.name = 'Calibri'
        font.size = Pt(11)

    def add_heading(self, text, level=1):
        """Add heading with consistent formatting"""
        heading = self.document.add_heading(text, level=level)
        return heading

    def add_paragraph(self, text, bold=False, italic=False, underline=False):
        """Add paragraph with formatting options"""
        p = self.document.add_paragraph()
        run = p.add_run(text)
        if bold:
            run.bold = True
        if italic:
            run.italic = True
        if underline:
            run.underline = True
        return p

    def add_bullet_point(self, text, level=0):
        """Add bullet point with indentation"""
        p = self.document.add_paragraph(style='List Bullet')
        p.text = text
        p.paragraph_format.left_indent = Inches(0.25 * level)

    def add_numbered_point(self, text, level=0):
        """Add numbered point with indentation"""
        p = self.document.add_paragraph(style='List Number')
        p.text = text
        p.paragraph_format.left_indent = Inches(0.25 * level)

    def create_title_page(self):
        """Create professional title page"""
        # Title
        title = self.document.add_heading('Employee Sentiment Analysis Project', 0)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        title.paragraph_format.space_after = Inches(0.5)

        # Subtitle
        subtitle = self.document.add_heading('Comprehensive Analysis Report', 1)
        subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
        subtitle.paragraph_format.space_after = Inches(0.3)

        # Author and date
        self.document.add_paragraph("")
        info_para = self.document.add_paragraph()
        info_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        info_para.add_run("Rahul Verma\n")
        info_para.add_run(f"Generated on: {datetime.now().strftime('%B %d, %Y')}").bold = True

        self.document.add_page_break()

    def add_executive_summary(self):
        """Add executive summary section"""
        self.add_heading('Executive Summary', 1)

        summary_text = """
This comprehensive report presents the findings of the Employee Sentiment Analysis Project,
which leveraged Natural Language Processing (NLP) and machine learning techniques to analyze
employee communication patterns. The project successfully transformed raw message data into
actionable insights for employee engagement monitoring and retention strategy development.

The analysis encompassed 2,191 messages from 10 employees over a two-year period, revealing
predominantly positive communication patterns with significant opportunities for targeted
interventions. The implementation of a predictive model with exceptional accuracy (R² = 0.903)
provides a robust foundation for proactive employee management.
"""
        self.add_paragraph(summary_text)

        # Key Metrics Table
        self.add_heading('Key Project Metrics', 2)

        metrics_data = [
            ['Total Messages Analyzed', '2,191'],
            ['Unique Employees', '10'],
            ['Analysis Period', 'January 2010 - December 2011'],
            ['Positive Sentiment Rate', '44.3%'],
            ['Flight Risk Cases Identified', '7 employees'],
            ['Predictive Model Accuracy (R²)', '0.903 (Excellent)'],
            ['Monthly Score Range', '-1.0 to 13.0'],
            ['Most Active Employee', 'lydia.delgado@enron.com (284 messages)']
        ]

        table = self.document.add_table(rows=len(metrics_data), cols=2)
        table.style = 'Table Grid'

        for i, (metric, value) in enumerate(metrics_data):
            row_cells = table.rows[i].cells
            row_cells[0].text = metric
            row_cells[1].text = value
            row_cells[0].paragraphs[0].runs[0].bold = True

        self.add_paragraph("")

    def add_methodology_section(self):
        """Add methodology and approach section"""
        self.add_heading('Methodology and Approach', 1)

        self.add_heading('Project Framework', 2)
        self.add_paragraph("The analysis followed a structured six-task framework:")

        tasks = [
            "Sentiment Labeling: Automated classification of message sentiments using TextBlob NLP",
            "Exploratory Data Analysis: Comprehensive data exploration and visualization",
            "Employee Score Calculation: Development of monthly sentiment scoring system",
            "Employee Ranking: Identification of top positive and negative performers",
            "Flight Risk Identification: Proactive risk assessment using dual methodology",
            "Predictive Modeling: Machine learning implementation for sentiment prediction"
        ]

        for task in tasks:
            self.add_bullet_point(task)

        self.add_heading('Sentiment Analysis Methodology', 2)
        self.add_paragraph("""
Sentiment labeling was performed using TextBlob, a Python NLP library, with the following
classification criteria based on polarity scores:
""")

        sentiment_criteria = [
            "Positive Sentiment: Polarity score > 0.1",
            "Negative Sentiment: Polarity score < -0.1",
            "Neutral Sentiment: -0.1 ≤ Polarity score ≤ 0.1"
        ]

        for criterion in sentiment_criteria:
            self.add_bullet_point(criterion)

        justification_text = """
This threshold-based approach was selected for its reproducibility, interpretability,
and reliability in processing English business communication. The methodology effectively
handled edge cases including empty messages and special characters while maintaining
consistent classification standards.
"""
        self.add_paragraph(justification_text)

        self.add_heading('Data Quality Assurance', 2)
        quality_points = [
            "Comprehensive data validation with no missing values detected",
            "Duplicate message screening with zero duplicates identified",
            "Date format standardization across the dataset",
            "Text preprocessing for consistent sentiment analysis",
            "Statistical validation of sentiment distribution patterns"
        ]

        for point in quality_points:
            self.add_bullet_point(point)

    def add_eda_findings(self):
        """Add EDA findings section"""
        self.add_heading('Exploratory Data Analysis Findings', 1)

        self.add_heading('Dataset Characteristics', 2)
        self.add_paragraph("""
The analysis encompassed a comprehensive dataset of organizational communications
with the following key characteristics:
""")

        dataset_stats = [
            "Total Volume: 2,191 messages spanning 24 months",
            "Employee Coverage: 10 unique employees across departments",
            "Temporal Range: January 2010 to December 2011",
            "Data Quality: Zero missing values or duplicates",
            "Communication Channels: Primarily email-based communications"
        ]

        for stat in dataset_stats:
            self.add_bullet_point(stat)

        self.add_heading('Sentiment Distribution Analysis', 2)
        self.add_paragraph("""
The sentiment analysis revealed a generally positive organizational communication
environment with the following distribution:
""")

        # Sentiment distribution table
        sentiment_data = [
            ['Neutral', '1,056 messages', '48.2%', 'Formal business communications'],
            ['Positive', '971 messages', '44.3%', 'Constructive and affirmative content'],
            ['Negative', '164 messages', '7.5%', 'Critical or concerning communications']
        ]

        headers = ['Sentiment', 'Count', 'Percentage', 'Characteristics']
        add_table_with_borders(self.document, sentiment_data, headers)

        self.add_paragraph("")

        # Insert Sentiment Distribution Chart
        image_path = os.path.join(self.visualizations_folder, 'sentiment_distribution.png')
        add_image(self.document, image_path)

        self.add_heading('Key Communication Insights', 2)
        insights = [
            "Positive-to-Negative Ratio: 5.9:1 indicates healthy communication balance",
            "Neutral Dominance: 48.2% suggests formal, business-focused communication style",
            "Low Negative Sentiment: 7.5% reflects generally positive organizational culture",
            "Employee Engagement: Varied participation levels with clear top communicators",
            "Temporal Patterns: Identifiable peak activity periods and seasonal trends"
        ]

        for insight in insights:
            self.add_bullet_point(insight)

        self.add_heading('Employee Communication Patterns', 2)
        self.add_paragraph("""
Analysis of individual employee communication patterns revealed significant variations
in engagement levels and sentiment expression:
""")

        employee_insights = [
            "Top Communicator: lydia.delgado@enron.com (284 messages, 13% of total)",
            "Consistent Participation: Multiple employees maintained regular communication",
            "Sentiment Consistency: Most employees showed stable sentiment patterns over time",
            "Message Length Variation: Diverse communication styles across employees"
        ]

        for insight in employee_insights:
            self.add_bullet_point(insight)

    def add_scoring_ranking_section(self):
        """Add employee scoring and ranking section"""
        self.add_heading('Employee Scoring and Ranking System', 1)

        self.add_heading('Scoring Methodology', 2)
        self.add_paragraph("""
A quantitative scoring system was developed to measure employee sentiment and engagement
on a monthly basis. The scoring methodology employed the following rules:
""")

        scoring_rules = [
            "Positive Message: +1 point (constructive, affirmative communication)",
            "Negative Message: -1 point (critical, concerning communication)",
            "Neutral Message: 0 points (formal, business-as-usual communication)",
            "Monthly Aggregation: Scores calculated for each calendar month",
            "Score Reset: Independent calculation for each monthly period"
        ]

        for rule in scoring_rules:
            self.add_bullet_point(rule)

        self.add_paragraph("""
This scoring system provides an objective, reproducible measure of employee engagement
while accounting for normal business communication patterns through the neutral category.
""")

        self.add_heading('Score Distribution Analysis', 2)
        self.add_paragraph("""
The scoring system produced meaningful differentiation in employee engagement levels:
""")

        score_analysis = [
            "Score Range: -1.0 to 13.0 points per month",
            "Average Monthly Score: 3.36 points across all employees",
            "Positive Skew: Majority of scores in positive range",
            "Performance Differentiation: Clear identification of engagement levels",
            "Temporal Consistency: Stable scoring patterns over time"
        ]

        for analysis in score_analysis:
            self.add_bullet_point(analysis)

         # Insert Score Distribution Chart
        image_path = os.path.join(self.visualizations_folder, 'score_distribution.png')
        add_image(self.document, image_path)

        self.add_heading('Employee Ranking Process', 2)
        self.add_paragraph("""
Monthly rankings were established to identify exceptional performers and opportunities
for support using the following methodology:
""")

        ranking_methodology = [
            "Top Positive Employees: Three highest monthly scores each period",
            "Concern Employees: Three lowest monthly scores each period",
            "Overall Rankings: Based on average monthly scores across all periods",
            "Tie-Breaking: Alphabetical order for identical scores",
            "Minimum Activity: Only employees with messages in period considered"
        ]

        for method in ranking_methodology:
            self.add_bullet_point(method)

        self.add_heading('Performance Leadership', 2)
        self.add_paragraph("""
The ranking analysis identified consistent performance patterns and leadership:
""")

        performance_findings = [
            "Top Performer: lydia.delgado@enron.com (Average Score: 4.4)",
            "Needs Support: rhonda.denton@enron.com (Average Score: 2.2)",
            "Performance Range: 2.2-point differential indicates engagement variability",
            "Consistent Contributors: Multiple employees maintained stable positive scores",
            "Improvement Opportunities: Identified through negative score patterns"
        ]

        for finding in performance_findings:
            self.add_bullet_point(finding)

    def add_flight_risk_section(self):
        """Add flight risk identification section"""
        self.add_heading('Flight Risk Identification and Analysis', 1)

        self.add_heading('Risk Assessment Methodology', 2)
        self.add_paragraph("""
A dual-methodology approach was implemented for comprehensive flight risk identification,
combining short-term detection with sustained pattern analysis:
""")

        self.add_heading('Method 1: Rolling 30-Day Window', 3)
        rolling_method = [
            "Threshold: 4+ negative messages within any 30-day period",
            "Purpose: Early detection of sudden sentiment deterioration",
            "Advantage: Identifies immediate intervention opportunities",
            "Coverage: Captures short-term concerning patterns"
        ]

        for point in rolling_method:
            self.add_bullet_point(point)

        self.add_heading('Method 2: Monthly Threshold', 3)
        monthly_method = [
            "Threshold: 4+ negative messages in any single month",
            "Purpose: Identification of sustained negative sentiment",
            "Advantage: Useful for strategic planning and review",
            "Coverage: Captures longer-term concerning patterns"
        ]

        for point in monthly_method:
            self.add_bullet_point(point)

        self.add_heading('Risk Identification Outcomes', 2)
        self.add_paragraph("""
The flight risk analysis identified several employees requiring attention and support:
""")

        risk_cases = [
            "Total Cases Identified: 7 employees meeting risk criteria",
            "Risk Periods: Multiple instances across different timeframes",
            "Severity Variation: Range from moderate to high concern levels",
            "Pattern Types: Both sudden deterioration and sustained negative patterns"
        ]

        for case in risk_cases:
            self.add_bullet_point(case)

        # Insert Flight Risk Cases Chart
        image_path = os.path.join(self.visualizations_folder, 'flight_risk_cases.png')
        add_image(self.document, image_path)

        # Example risk cases table
        self.add_heading('Representative Risk Cases', 3)
        risk_examples = [
            ['bobette.riner@ipgdirect.com', '2010-11-02 to 2010-11-17', '4 messages in 15 days'],
            ['john.arnold@enron.com', '2010-10-14 to 2010-11-13', '4 messages in 30 days'],
            ['lydia.delgado@enron.com', '2011-12-11 to 2011-12-21', '4 messages in 10 days']
        ]

        headers = ['Employee', 'Risk Period', 'Pattern']
        add_table_with_borders(self.document, risk_examples, headers)

        self.add_heading('Risk Management Recommendations', 2)
        recommendations = [
            "Proactive Monitoring: Regular review of employees approaching risk thresholds",
            "Targeted Interventions: Customized support programs for at-risk employees",
            "Mentorship Programs: Pairing high-risk with high-performing employees",
            "Communication Training: Development of positive communication skills",
            "Management Awareness: Training for early identification of concerning patterns",
            "Support Resources: Access to professional development and counseling"
        ]

        for recommendation in recommendations:
            self.add_bullet_point(recommendation)

    def add_predictive_model_section(self):
        """Add predictive modeling section"""
        self.add_heading('Predictive Modeling and Machine Learning', 1)

        self.add_heading('Model Development', 2)
        self.add_paragraph("""
A Linear Regression model was developed to predict employee sentiment scores based on
communication patterns and engagement metrics. The model demonstrated exceptional
performance in capturing the underlying patterns in employee sentiment.
""")

        self.add_heading('Model Performance Excellence', 2)
        self.add_paragraph("""
The predictive model achieved outstanding results across all evaluation metrics:
""")

        performance_metrics = [
            "R² Score: 0.9031 (Explains 90.3% of variance in sentiment scores)",
            "Mean Squared Error: 0.0209 (Minimal prediction error)",
            "Mean Absolute Error: 0.1129 (Low absolute deviation)",
            "Root Mean Squared Error: 0.1446 (Excellent prediction accuracy)",
            "Model Significance: Strong statistical validity and reliability"
        ]

        for metric in performance_metrics:
            self.add_bullet_point(metric)

        # Insert Model Performance Chart
        image_path = os.path.join(self.visualizations_folder, 'model_performance.png')
        add_image(self.document, image_path)

        self.add_paragraph("""
This level of predictive accuracy places the model in the 'excellent' category for
regression analysis, providing a highly reliable tool for employee sentiment prediction.
""")

        self.add_heading('Feature Importance Analysis', 2)
        self.add_paragraph("""
The model identified several key factors significantly influencing employee sentiment scores:
""")

        feature_analysis = [
            "avg_messages_per_month: Strongest positive predictor (coefficient: 0.1966)",
            "total_messages: Significant positive impact (coefficient: 0.1966)",
            "negativity_ratio: Primary negative predictor (coefficient: -0.1529)",
            "engagement_rate: Moderate positive influence (coefficient: 0.0837)",
            "positivity_ratio: Minor negative correlation (coefficient: -0.0390)",
            "active_months: Neutral impact (coefficient: 0.0000)"
        ]

        for feature in feature_analysis:
            self.add_bullet_point(feature)

        self.add_heading('Business Applications and Value', 2)
        self.add_paragraph("""
The predictive model enables several valuable business applications for proactive
employee management and strategic planning:
""")

        applications = [
            "Early Warning System: Proactive identification of engagement deterioration",
            "Strategic Planning: Data-driven resource allocation for employee support",
            "Performance Management: Objective evaluation of engagement initiatives",
            "Retention Strategy: Targeted interventions based on predictive insights",
            "Leadership Development: Identification of positive influence patterns",
            "Organizational Health: Continuous monitoring of communication climate"
        ]

        for application in applications:
            self.add_bullet_point(application)

        self.add_paragraph("""
The model's exceptional accuracy ensures reliable decision support for management
interventions and strategic employee engagement initiatives.
""")

    def add_conclusion_recommendations(self):
        """Add conclusion and recommendations section"""
        self.add_heading('Conclusions and Strategic Recommendations', 1)

        self.add_heading('Key Conclusions', 2)
        self.add_paragraph("""
Based on the comprehensive analysis of employee communication patterns and sentiment,
the following key conclusions are drawn:
""")

        conclusions = [
            "Positive Organizational Climate: Generally positive communication patterns with healthy sentiment balance",
            "Effective Monitoring Framework: Successful implementation of automated sentiment analysis and scoring",
            "Proactive Risk Management: Reliable identification of employees requiring support and intervention",
            "Predictive Capability: Exceptional model performance enabling forward-looking management",
            "Data-Driven Insights: Transformation of communication data into actionable business intelligence",
            "Scalable Methodology: Reproducible framework applicable across organizational contexts"
        ]

        for conclusion in conclusions:
            self.add_bullet_point(conclusion)

        self.add_heading('Strategic Recommendations', 2)
        self.add_paragraph("""
To leverage the insights gained from this analysis and enhance employee engagement,
the following strategic recommendations are proposed:
""")

        strategic_recommendations = [
            "Implement Continuous Monitoring: Establish ongoing sentiment analysis as standard HR practice",
            "Develop Targeted Interventions: Create customized support programs for identified risk cases",
            "Leverage Predictive Insights: Utilize the model for proactive engagement management",
            "Enhance Communication Training: Develop programs to improve positive communication patterns",
            "Establish Recognition Programs: Acknowledge and reward consistently positive contributors",
            "Integrate with HR Systems: Embed sentiment analysis in existing performance management",
            "Conduct Regular Reviews: Schedule periodic analysis updates and strategy refinement"
        ]

        for recommendation in strategic_recommendations:
            self.add_bullet_point(recommendation)

        self.add_heading('Immediate Action Items', 2)
        self.add_paragraph("""
For immediate implementation to address current findings and opportunities:
""")

        actions = [
            "Review and support the 7 identified flight risk employees",
            "Recognize and learn from top positive performers' communication patterns",
            "Implement monthly sentiment score reporting for management review",
            "Establish mentorship pairings between high and low scoring employees",
            "Conduct training on positive communication practices",
            "Set up automated alerts for employees approaching risk thresholds"
        ]

        for action in actions:
            self.add_bullet_point(action)

        self.add_heading('Future Development Opportunities', 2)
        self.add_paragraph("""
To further enhance the sentiment analysis capability and organizational impact:
""")

        future_enhancements = [
            "Expand analysis to include additional communication channels and platforms",
            "Incorporate organizational hierarchy and reporting relationships",
            "Develop real-time sentiment monitoring dashboard for management",
            "Integrate with employee performance and satisfaction survey data",
            "Explore advanced machine learning techniques for enhanced prediction",
            "Conduct longitudinal studies to track sentiment trends over extended periods",
            "Develop department-specific sentiment benchmarks and best practices"
        ]

        for enhancement in future_enhancements:
            self.add_bullet_point(enhancement)

        self.add_paragraph("""
This comprehensive analysis provides a strong foundation for data-driven employee
engagement strategy and represents a significant advancement in organizational
analytics capability.
""")

    def generate_report(self, output_path='Employee_Sentiment_Analysis_Final_Report.docx'):
        """Generate the complete final report"""
        print("📝 Generating Comprehensive Final Report...")

        # Create all report sections
        self.create_title_page()
        self.add_executive_summary()
        self.add_methodology_section()
        self.add_eda_findings()
        self.add_scoring_ranking_section()
        self.add_flight_risk_section()
        self.add_predictive_model_section()
        self.add_conclusion_recommendations()

        # Save the document
        self.document.save(output_path)
        print(f"✅ Final report successfully generated: {output_path}")

        return output_path

def main():
    """Main function to execute report generation"""
    try:
        print("🚀 Starting Final Report Generation...")
        print("=" * 60)

        # Initialize and generate report
        report_generator = FinalReportGenerator()
        output_file = report_generator.generate_report()

        print(f"\n🎉 Final Report Generation Complete!")
        print("=" * 60)
        print(f"📄 Report Location: {output_file}")
        print(f"📊 Report Contents:")
        print("   ✅ Executive Summary with Key Metrics")
        print("   ✅ Methodology and Approach Description")
        print("   ✅ Exploratory Data Analysis Findings")
        print("   ✅ Employee Scoring and Ranking System")
        print("   ✅ Flight Risk Identification and Analysis")
        print("   ✅ Predictive Modeling and Evaluation")
        print("   ✅ Strategic Conclusions and Recommendations")
        print("\n📋 Report Features:")
        print("   • Professional formatting and structure")
        print("   • Data tables and statistical summaries")
        print("   • Actionable insights and recommendations")
        print("   • Management-ready presentation format")

    except Exception as e:
        print(f"❌ Error during report generation: {e}")
        raise

if __name__ == "__main__":
    main()
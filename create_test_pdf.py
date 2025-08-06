#!/usr/bin/env python3
"""
Create a test PDF for demonstrating the PDF Chat Application
"""

try:
    from reportlab.pdfgen import canvas
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.styles import getSampleStyleSheet
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
    
    def create_test_pdf():
        filename = "sample_ai_document.pdf"
        
        # Create a simple PDF with reportlab
        c = canvas.Canvas(filename, pagesize=letter)
        width, height = letter
        
        # Title
        c.setFont("Helvetica-Bold", 20)
        c.drawString(50, height - 50, "Artificial Intelligence and Machine Learning")
        
        # Content
        c.setFont("Helvetica", 12)
        y_position = height - 100
        
        content = [
            "Introduction to AI and ML",
            "",
            "Artificial Intelligence (AI) is a branch of computer science that aims to create",
            "intelligent machines that can perform tasks that typically require human intelligence.",
            "These tasks include learning, reasoning, problem-solving, perception, and language",
            "understanding.",
            "",
            "Machine Learning (ML) is a subset of AI that focuses on the development of algorithms",
            "and statistical models that enable computers to improve their performance on a specific",
            "task through experience, without being explicitly programmed.",
            "",
            "Key Concepts:",
            "",
            "1. Supervised Learning: Learning with labeled training data",
            "   - Classification: Predicting categories or classes",
            "   - Regression: Predicting continuous numerical values",
            "",
            "2. Unsupervised Learning: Learning patterns from unlabeled data",
            "   - Clustering: Grouping similar data points",
            "   - Dimensionality Reduction: Simplifying data while preserving information",
            "",
            "3. Reinforcement Learning: Learning through interaction with an environment",
            "   - Agent learns to make decisions by receiving rewards or penalties",
            "",
            "Applications of AI and ML:",
            "",
            "- Healthcare: Medical diagnosis, drug discovery, personalized treatment",
            "- Finance: Fraud detection, algorithmic trading, credit scoring",
            "- Transportation: Autonomous vehicles, route optimization",
            "- Technology: Natural language processing, computer vision, recommendation systems",
            "- Education: Personalized learning, intelligent tutoring systems",
            "",
            "Popular ML Algorithms:",
            "",
            "- Linear Regression: For predicting continuous values",
            "- Decision Trees: For classification and regression tasks",
            "- Random Forest: Ensemble method combining multiple decision trees",
            "- Support Vector Machines (SVM): For classification and regression",
            "- Neural Networks: Inspired by biological neural networks",
            "- Deep Learning: Neural networks with multiple hidden layers",
            "",
            "Challenges in AI and ML:",
            "",
            "- Data Quality: Need for clean, relevant, and sufficient data",
            "- Bias and Fairness: Ensuring algorithms don't discriminate",
            "- Interpretability: Understanding how models make decisions",
            "- Privacy and Security: Protecting sensitive information",
            "- Computational Resources: High processing power requirements",
            "",
            "Future of AI and ML:",
            "",
            "The field continues to evolve rapidly with advances in:",
            "- Quantum computing applications",
            "- Federated learning for privacy-preserving ML",
            "- AutoML for automated machine learning",
            "- Edge AI for on-device intelligence",
            "- Explainable AI for better model interpretability"
        ]
        
        for line in content:
            if y_position < 50:  # Start new page if needed
                c.showPage()
                y_position = height - 50
                c.setFont("Helvetica", 12)
            
            if line.startswith("Key Concepts:") or line.startswith("Applications") or line.startswith("Popular ML") or line.startswith("Challenges") or line.startswith("Future of"):
                c.setFont("Helvetica-Bold", 14)
            elif line.startswith(("1.", "2.", "3.", "-")):
                c.setFont("Helvetica", 11)
            else:
                c.setFont("Helvetica", 12)
            
            c.drawString(50, y_position, line)
            y_position -= 20
        
        c.save()
        print(f"✅ Created test PDF: {filename}")
        return filename

    if __name__ == "__main__":
        create_test_pdf()

except ImportError:
    print("⚠️  reportlab not installed. Creating a simple text-based PDF alternative...")
    
    # Alternative: Create a simple text file that can be converted to PDF
    def create_simple_test_file():
        filename = "sample_ai_document.txt"
        
        content = """Artificial Intelligence and Machine Learning

Introduction to AI and ML

Artificial Intelligence (AI) is a branch of computer science that aims to create intelligent machines that can perform tasks that typically require human intelligence. These tasks include learning, reasoning, problem-solving, perception, and language understanding.

Machine Learning (ML) is a subset of AI that focuses on the development of algorithms and statistical models that enable computers to improve their performance on a specific task through experience, without being explicitly programmed.

Key Concepts:

1. Supervised Learning: Learning with labeled training data
   - Classification: Predicting categories or classes
   - Regression: Predicting continuous numerical values

2. Unsupervised Learning: Learning patterns from unlabeled data
   - Clustering: Grouping similar data points
   - Dimensionality Reduction: Simplifying data while preserving information

3. Reinforcement Learning: Learning through interaction with an environment
   - Agent learns to make decisions by receiving rewards or penalties

Applications of AI and ML:

- Healthcare: Medical diagnosis, drug discovery, personalized treatment
- Finance: Fraud detection, algorithmic trading, credit scoring
- Transportation: Autonomous vehicles, route optimization
- Technology: Natural language processing, computer vision, recommendation systems
- Education: Personalized learning, intelligent tutoring systems

Popular ML Algorithms:

- Linear Regression: For predicting continuous values
- Decision Trees: For classification and regression tasks
- Random Forest: Ensemble method combining multiple decision trees
- Support Vector Machines (SVM): For classification and regression
- Neural Networks: Inspired by biological neural networks
- Deep Learning: Neural networks with multiple hidden layers

Challenges in AI and ML:

- Data Quality: Need for clean, relevant, and sufficient data
- Bias and Fairness: Ensuring algorithms don't discriminate
- Interpretability: Understanding how models make decisions
- Privacy and Security: Protecting sensitive information
- Computational Resources: High processing power requirements

Future of AI and ML:

The field continues to evolve rapidly with advances in:
- Quantum computing applications
- Federated learning for privacy-preserving ML
- AutoML for automated machine learning
- Edge AI for on-device intelligence
- Explainable AI for better model interpretability
"""
        
        with open(filename, 'w') as f:
            f.write(content)
        
        print(f"✅ Created test text file: {filename}")
        print("💡 You can convert this to PDF using online tools or install reportlab:")
        print("   pip install reportlab")
        return filename
    
    if __name__ == "__main__":
        create_simple_test_file()
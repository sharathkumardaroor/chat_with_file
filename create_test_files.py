#!/usr/bin/env python3
"""
Create test files for demonstrating the multi-format PDF Chat Application
"""

import json
import csv
import os

def create_test_txt():
    """Create a test TXT file"""
    content = """Machine Learning Fundamentals

Machine Learning (ML) is a subset of artificial intelligence that enables computers to learn and improve from experience without being explicitly programmed.

Key Types of Machine Learning:

1. Supervised Learning
   - Uses labeled training data
   - Examples: Classification, Regression
   - Algorithms: Linear Regression, Decision Trees, SVM

2. Unsupervised Learning
   - Finds patterns in unlabeled data
   - Examples: Clustering, Dimensionality Reduction
   - Algorithms: K-Means, PCA, Hierarchical Clustering

3. Reinforcement Learning
   - Learns through interaction with environment
   - Uses rewards and penalties
   - Applications: Game playing, Robotics, Autonomous vehicles

Popular ML Libraries:
- Python: scikit-learn, TensorFlow, PyTorch
- R: caret, randomForest, e1071
- Java: Weka, Deeplearning4j

Applications:
- Healthcare: Medical diagnosis, drug discovery
- Finance: Fraud detection, algorithmic trading
- Technology: Recommendation systems, natural language processing
- Transportation: Autonomous vehicles, route optimization
"""
    
    with open("ml_fundamentals.txt", "w") as f:
        f.write(content)
    print("✅ Created ml_fundamentals.txt")

def create_test_csv():
    """Create a test CSV file"""
    data = [
        ["Algorithm", "Type", "Use_Case", "Accuracy", "Training_Time"],
        ["Linear Regression", "Supervised", "Regression", "0.85", "Fast"],
        ["Decision Tree", "Supervised", "Classification", "0.82", "Medium"],
        ["Random Forest", "Supervised", "Both", "0.89", "Medium"],
        ["SVM", "Supervised", "Classification", "0.87", "Slow"],
        ["K-Means", "Unsupervised", "Clustering", "N/A", "Fast"],
        ["Neural Network", "Supervised", "Both", "0.91", "Slow"],
        ["Naive Bayes", "Supervised", "Classification", "0.78", "Fast"],
        ["Logistic Regression", "Supervised", "Classification", "0.83", "Fast"],
        ["PCA", "Unsupervised", "Dimensionality Reduction", "N/A", "Fast"],
        ["DBSCAN", "Unsupervised", "Clustering", "N/A", "Medium"]
    ]
    
    with open("ml_algorithms.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(data)
    print("✅ Created ml_algorithms.csv")

def create_test_json():
    """Create a test JSON file"""
    data = {
        "machine_learning_course": {
            "title": "Introduction to Machine Learning",
            "duration": "12 weeks",
            "difficulty": "Intermediate",
            "prerequisites": ["Python Programming", "Statistics", "Linear Algebra"],
            "modules": [
                {
                    "week": 1,
                    "topic": "Introduction to ML",
                    "concepts": ["What is ML", "Types of ML", "Applications"],
                    "assignments": ["Setup Environment", "Basic Data Analysis"]
                },
                {
                    "week": 2,
                    "topic": "Data Preprocessing",
                    "concepts": ["Data Cleaning", "Feature Engineering", "Normalization"],
                    "assignments": ["Clean Dataset", "Feature Selection"]
                },
                {
                    "week": 3,
                    "topic": "Supervised Learning",
                    "concepts": ["Linear Regression", "Classification", "Model Evaluation"],
                    "assignments": ["Build Regression Model", "Classification Project"]
                },
                {
                    "week": 4,
                    "topic": "Unsupervised Learning",
                    "concepts": ["Clustering", "PCA", "Association Rules"],
                    "assignments": ["Customer Segmentation", "Dimensionality Reduction"]
                }
            ],
            "tools": {
                "programming_languages": ["Python", "R"],
                "libraries": ["scikit-learn", "pandas", "numpy", "matplotlib"],
                "platforms": ["Jupyter Notebook", "Google Colab", "Kaggle"]
            },
            "assessment": {
                "assignments": "40%",
                "midterm_exam": "25%",
                "final_project": "35%"
            },
            "instructor": {
                "name": "Dr. Sarah Johnson",
                "email": "sarah.johnson@university.edu",
                "office_hours": "Tuesdays and Thursdays 2-4 PM"
            }
        }
    }
    
    with open("ml_course.json", "w") as f:
        json.dump(data, f, indent=2)
    print("✅ Created ml_course.json")

def create_test_md():
    """Create a test Markdown file"""
    content = """# Deep Learning Guide

## What is Deep Learning?

Deep Learning is a subset of machine learning that uses artificial neural networks with multiple layers (hence "deep") to model and understand complex patterns in data.

## Key Concepts

### Neural Networks
- **Neurons**: Basic processing units
- **Layers**: Input, Hidden, Output layers
- **Weights and Biases**: Parameters that get learned
- **Activation Functions**: ReLU, Sigmoid, Tanh

### Popular Architectures

#### Convolutional Neural Networks (CNNs)
- Used for image processing
- Key components: Convolution, Pooling, Fully Connected layers
- Applications: Image classification, object detection

#### Recurrent Neural Networks (RNNs)
- Used for sequential data
- Variants: LSTM, GRU
- Applications: Natural language processing, time series

#### Transformers
- Attention mechanism
- State-of-the-art for NLP
- Examples: BERT, GPT, T5

## Frameworks

| Framework | Company | Language | Strengths |
|-----------|---------|----------|-----------|
| TensorFlow | Google | Python | Production ready, TensorBoard |
| PyTorch | Meta | Python | Research friendly, Dynamic graphs |
| Keras | Independent | Python | High-level API, Easy to use |
| JAX | Google | Python | Fast compilation, Functional programming |

## Training Process

1. **Data Preparation**
   - Collect and clean data
   - Split into train/validation/test sets
   - Data augmentation (if needed)

2. **Model Design**
   - Choose architecture
   - Define loss function
   - Select optimizer

3. **Training**
   - Forward pass
   - Compute loss
   - Backward pass (backpropagation)
   - Update weights

4. **Evaluation**
   - Test on validation set
   - Adjust hyperparameters
   - Final evaluation on test set

## Best Practices

- Start with simple models
- Use pre-trained models when possible
- Monitor for overfitting
- Use proper evaluation metrics
- Document your experiments

## Resources

- **Books**: "Deep Learning" by Ian Goodfellow
- **Courses**: Fast.ai, Coursera Deep Learning Specialization
- **Papers**: arXiv.org for latest research
- **Code**: GitHub repositories and Kaggle competitions
"""
    
    with open("deep_learning_guide.md", "w") as f:
        f.write(content)
    print("✅ Created deep_learning_guide.md")

def main():
    """Create all test files"""
    print("🚀 Creating test files for multi-format chat application...")
    print("=" * 60)
    
    create_test_txt()
    create_test_csv()
    create_test_json()
    create_test_md()
    
    print("\n" + "=" * 60)
    print("🎉 All test files created successfully!")
    print("\nFiles created:")
    print("- ml_fundamentals.txt (Text file about ML basics)")
    print("- ml_algorithms.csv (CSV with algorithm comparison)")
    print("- ml_course.json (JSON with course structure)")
    print("- deep_learning_guide.md (Markdown guide)")
    print("\n💡 You can now upload these files to test the multi-format support!")

if __name__ == "__main__":
    main()
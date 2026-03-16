# Mini AI Model Trainer Framework 🧠

A lightweight, educational Python framework that simulates how modern ML frameworks like PyTorch and scikit-learn organize their model training pipelines. Built to demonstrate all core Object-Oriented Programming (OOP) concepts in Python.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![OOP](https://img.shields.io/badge/OOP-Concepts%20%E2%9C%94-orange.svg)

## 📚 What You'll Learn

This project is a practical tutorial demonstrating **11 core OOP concepts**:
- ✓ Class & Instance Attributes
- ✓ Abstraction (Abstract Base Classes)
- ✓ Single Inheritance
- ✓ Method Overriding
- ✓ `super()` function
- ✓ Polymorphism
- ✓ Composition
- ✓ Aggregation
- ✓ Magic Methods
- ✓ Instance Methods
- ✓ Encapsulation

## 🚀 Features

- **Educational Focus**: Perfect for understanding OOP principles in Python
- **Real-World Architecture**: Mimics industry-standard ML framework design
- **Extensible Design**: Easily add new model types
- **Polymorphic Training Pipeline**: Single interface for different model types
- **Configuration Management**: Centralized config handling
- **Clean Code**: Well-documented with inline OOP concept labels

## 🏗️ Architecture

```
┌─────────────────────────────────────────┐
│                 Trainer                 │
│  (Orchestrates training pipeline)       │
│  - Aggregation: Uses DataLoader         │
│  - Polymorphism: Works with any model   │
└──────────────┬──────────────────────────┘
               │
    ┌──────────┴──────────┐
    ▼                     ▼
┌─────────┐         ┌─────────────┐
│ BaseModel│         │ DataLoader  │
│ (ABC)    │         │ (Holds data)│
└────┬────┘         └─────────────┘
     │ Composition         ▲
     │ (Has config)        │ Aggregation
     ▼                     │
┌──────────────────────────────┐
│  Concrete Models             │
│  - LinearRegressionModel     │
│  - NeuralNetworkModel        │
└──────────────────────────────┘
```

## 🎯 OOP Concepts in Action

Each class demonstrates specific OOP concepts:

| Class | OOP Concepts Demonstrated |
|-------|---------------------------|
| **ModelConfig** | Instance Attributes, Magic Method (`__repr__`) |
| **BaseModel** | Class Attribute, Abstraction (ABC), Composition |
| **LinearRegressionModel** | Single Inheritance, Method Overriding, `super()` |
| **NeuralNetworkModel** | Single Inheritance, Method Overriding, Custom Attributes |
| **DataLoader** | Encapsulation (simple data container) |
| **Trainer** | Aggregation, Polymorphism |

## 📦 Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/mini-ai-model-trainer.git
cd mini-ai-model-trainer

# No external dependencies required!
# Uses only Python standard library
```

## 🏃‍♂️ Quick Start

### Run the Framework

```bash
python ai_trainer_framework.py
```

### Expected Output

```
[Config] LinearRegression | lr=0.01 | epochs=10
[Config] NeuralNetwork | lr=0.001 | epochs=20
Models created: 2

--- Training LinearRegression ---
LinearRegression: Training on 5 samples for 10 epochs (lr=0.01)
LinearRegression: Evaluation MSE = 0.052

--- Training NeuralNetwork ---
NeuralNetwork [64, 32, 1]: Training on 5 samples for 20 epochs (lr=0.001)
NeuralNetwork: Evaluation Accuracy = 89.6%
```

## 💡 Usage Example

```python
from ai_trainer_framework import (
    LinearRegressionModel,
    NeuralNetworkModel,
    DataLoader,
    Trainer
)

# Create sample data
data = [1.0, 2.0, 3.0, 4.0, 5.0]

# Create models
linear_model = LinearRegressionModel(learning_rate=0.01, epochs=10)
neural_model = NeuralNetworkModel(layers=[64, 32, 1], learning_rate=0.001)

# Create data loader
loader = DataLoader(data)

# Train and evaluate
trainer = Trainer(linear_model, loader)
trainer.run()  # Polymorphism in action!

# Works with any BaseModel subclass
trainer_neural = Trainer(neural_model, loader)
trainer_neural.run()
```

## 🧱 Project Structure

```
mini-ai-model-trainer/
├── ai_trainer_framework.py    # Main implementation
├── README.md                  # This file
├── rules.txt                  # Assignment requirements
├── assignment.txt             # Assignment details
└── .gitignore
```

## 🎓 Learning Path

1. **Start with BaseModel**: Understand abstract base classes and composition
2. **Explore Concrete Models**: See inheritance and method overriding in action
3. **Examine Trainer**: Learn about aggregation and polymorphism
4. **Analyze DataLoader**: See simple encapsulation
5. **Trace the Execution**: Follow how `super()` chains initialization

### Key Code Locations

```python
# Class Attribute - Line 26
class BaseModel(ABC):
    model_count = 0

# Abstraction - Lines 35-40
@abstractmethod
def train(self, data):
    pass

# Composition - Line 31
def __init__(self, config: ModelConfig):
    self.config = config  # owns config

# Aggregation - Line 106
def __init__(self, model: BaseModel, data_loader: DataLoader):
    self.model = model
    self.data_loader = data_loader  # receives from outside

# Polymorphism - Lines 113-119
def run(self):
    self.model.train(self.data_loader.get_data())  # works with any BaseModel
```

## 🛠️ Extending the Framework

Add your own model type in 3 simple steps:

```python
# 1. Create your model class
class YourCustomModel(BaseModel):
    def __init__(self, learning_rate=0.01, epochs=10):
        config = ModelConfig("YourCustomModel", learning_rate, epochs)
        super().__init__(config)

    def train(self, data):
        print(f"YourCustomModel: Training...")

    def evaluate(self, data):
        print(f"YourCustomModel: Evaluating...")

# 2. Create and use it
custom_model = YourCustomModel(learning_rate=0.02, epochs=15)
trainer = Trainer(custom_model, data_loader)
trainer.run()

# 3. Done! Polymorphism makes it work automatically
```

## 🎯 Design Patterns Used

- **Strategy Pattern**: Different training strategies per model type
- **Template Method Pattern**: BaseModel defines the training template
- **Composition Pattern**: Models compose their configuration
- **Dependency Injection**: Trainer receives dependencies via constructor

## 📖 Why This Project?

This framework bridges the gap between learning OOP concepts and understanding real-world ML framework architecture. You'll see how:

- **PyTorch** uses inheritance for different layer types
- **scikit-learn** uses polymorphism for estimator compatibility
- **TensorFlow** uses configuration objects for hyperparameter management

## 🤝 Contributing

Contributions welcome! Here are some ideas:

1. Add more model types (Decision Trees, SVM, K-Means)
2. Implement early stopping and checkpointing
3. Add visualization of training progress
4. Create unit tests
5. Add support for batch training
6. Implement data preprocessing pipeline

## 📝 License

MIT License - feel free to use this project for learning or building your own ML framework!

## 🙏 Acknowledgments

- Built as an educational project for understanding OOP in Python
- Inspired by the architecture of PyTorch and scikit-learn
- Perfect for computer science students and ML beginners

---

**⭐ Star this repo if you found it helpful!**
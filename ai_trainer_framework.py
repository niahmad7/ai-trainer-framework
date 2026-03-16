"""
Mini AI Model Trainer Framework
Demonstrates all core OOP concepts: abstraction, inheritance, polymorphism,
composition, aggregation, and more.
"""

from abc import ABC, abstractmethod


# ============================================================================
# OOP Concept 10: Magic Method - __repr__ on ModelConfig
# ============================================================================
class ModelConfig:
    """
    Stores model configuration settings.
    OOP Concept: Instance Attribute - learning_rate and epochs are instance attributes
    """
    def __init__(self, model_name, learning_rate=0.01, epochs=10):
        # OOP Concept: Instance Attribute - storing configuration as instance attributes
        self.model_name = model_name
        self.learning_rate = learning_rate
        self.epochs = epochs

    # OOP Concept 10: Magic Method - __repr__ provides string representation
    def __repr__(self):
        return f"[Config] {self.model_name} | lr={self.learning_rate} | epochs={self.epochs}"


# ============================================================================
# OOP Concept 3: Abstraction (ABC) - BaseModel is an abstract base class
# ============================================================================
class BaseModel(ABC):
    """
    Abstract Base Class for all models.
    OOP Concept: Class Attribute - model_count tracks total models created
    """
    # OOP Concept: Class Attribute - shared across all instances
    model_count = 0

    def __init__(self, config: ModelConfig):
        # OOP Concept: Composition - BaseModel owns a ModelConfig instance
        self.config = config
        # Increment class attribute whenever a model is created
        BaseModel.model_count += 1

    # OOP Concept 3: Abstraction (ABC) - Abstract methods that must be implemented
    @abstractmethod
    def train(self, data):
        pass

    @abstractmethod
    def evaluate(self, data):
        pass


# ============================================================================
# OOP Concept 4: Single Inheritance - LinearRegressionModel inherits from BaseModel
# ============================================================================
class LinearRegressionModel(BaseModel):
    """
    Concrete implementation of Linear Regression Model.
    OOP Concepts: Inheritance, Method Overriding, super()
    """

    # OOP Concept 6: super() - Child __init__ calling parent __init__
    def __init__(self, learning_rate=0.01, epochs=10):
        # Create config object and pass to parent using super()
        config = ModelConfig("LinearRegression", learning_rate, epochs)
        # OOP Concept 6: super() - Call parent class __init__
        super().__init__(config)

    # OOP Concept 5: Method Overriding - Override train() from BaseModel
    def train(self, data):
        """Train the linear regression model."""
        data_size = len(data) if data else 0
        print(f"LinearRegression: Training on {data_size} samples for {self.config.epochs} epochs (lr={self.config.learning_rate})")

    # OOP Concept 5: Method Overriding - Override evaluate() from BaseModel
    def evaluate(self, data):
        """Evaluate the linear regression model."""
        # Simulate MSE calculation
        import random
        mse = round(random.uniform(0.01, 0.1), 3)
        print(f"LinearRegression: Evaluation MSE = {mse}")


# ============================================================================
# OOP Concept 4: Single Inheritance - NeuralNetworkModel inherits from BaseModel
# ============================================================================
class NeuralNetworkModel(BaseModel):
    """
    Concrete implementation of Neural Network Model.
    OOP Concepts: Inheritance, Method Overriding, Method Overloading
    """

    def __init__(self, layers=None, learning_rate=0.001, epochs=20):
        # Default layers if not provided
        if layers is None:
            layers = [64, 32, 1]

        config = ModelConfig("NeuralNetwork", learning_rate, epochs)
        # OOP Concept 6: super() - Call parent class __init__
        super().__init__(config)
        # Instance attribute specific to NeuralNetworkModel
        self.layers = layers

    # OOP Concept 5: Method Overriding - Override train() from BaseModel
    def train(self, data):
        """Train the neural network model."""
        data_size = len(data) if data else 0
        print(f"NeuralNetwork {self.layers}: Training on {data_size} samples for {self.config.epochs} epochs (lr={self.config.learning_rate})")

    # OOP Concept 5: Method Overriding - Override evaluate() from BaseModel
    def evaluate(self, data):
        """Evaluate the neural network model."""
        # Simulate accuracy calculation
        import random
        accuracy = round(random.uniform(85, 95), 1)
        print(f"NeuralNetwork: Evaluation Accuracy = {accuracy}%")


# ============================================================================
# OOP Concept 9: Aggregation - DataLoader is passed to Trainer externally
# ============================================================================
class DataLoader:
    """
    DataLoader class that holds a dataset.
    OOP Concept: Aggregation - Will be passed to Trainer from outside
    """
    def __init__(self, data):
        self.data = data

    def get_data(self):
        """Return the dataset."""
        return self.data


# ============================================================================
# OOP Concept 7: Polymorphism - Trainer works with any BaseModel
# ============================================================================
class Trainer:
    """
    Trainer orchestrates the training pipeline.
    OOP Concept 7: Polymorphism - run() works with any BaseModel subclass
    OOP Concept 9: Aggregation - Receives DataLoader externally
    """

    def __init__(self, model: BaseModel, data_loader: DataLoader):
        # OOP Concept: Aggregation - DataLoader is passed from outside
        self.model = model
        self.data_loader = data_loader

    # OOP Concept 11: Instance Method - run() is an instance method
    def run(self):
        """
        Execute the training pipeline.
        OOP Concept 7: Polymorphism - works with any BaseModel instance
        """
        print(f"\n--- Training {self.model.config.model_name} ---")
        # Polymorphism: calls the appropriate train() method for the model type
        self.model.train(self.data_loader.get_data())
        # Polymorphism: calls the appropriate evaluate() method for the model type
        self.model.evaluate(self.data_loader.get_data())


# ============================================================================
# Main Execution
# ============================================================================
if __name__ == "__main__":
    # Create sample data
    sample_data = [1.0, 2.0, 3.0, 4.0, 5.0]

    # Create models
    # OOP Concept: Instance - creating instances of concrete model classes
    linear_model = LinearRegressionModel(learning_rate=0.01, epochs=10)
    neural_model = NeuralNetworkModel(layers=[64, 32, 1], learning_rate=0.001, epochs=20)

    # Create data loader
    # OOP Concept: Aggregation - DataLoader passed to Trainer
    data_loader = DataLoader(sample_data)

    # Print configuration info (using __repr__ magic method)
    print(linear_model.config)
    print(neural_model.config)

    # Print total models created
    # OOP Concept: Class Attribute - accessing model_count
    print(f"Models created: {BaseModel.model_count}")

    # Create trainers and run training
    # OOP Concept 7: Polymorphism - Trainer works with different model types
    linear_trainer = Trainer(linear_model, data_loader)
    neural_trainer = Trainer(neural_model, data_loader)

    # Execute training pipeline
    linear_trainer.run()
    neural_trainer.run()


# ============================================================================
# OOP Concepts Summary:
# ============================================================================
"""
1. Class Attribute: BaseModel.model_count
2. Instance Attribute: ModelConfig.learning_rate, model.config
3. Abstraction (ABC): BaseModel with @abstractmethod
4. Single Inheritance: LinearRegressionModel → BaseModel, NeuralNetworkModel → BaseModel
5. Method Overriding: train() and evaluate() in each model
6. super(): Child __init__ calling parent __init__
7. Polymorphism: Trainer.run() works with any BaseModel
8. Composition: BaseModel owns a ModelConfig instance
9. Aggregation: Trainer receives DataLoader externally
10. Magic Method: __repr__ on ModelConfig
11. Instance Method: All train(), evaluate(), run()
"""
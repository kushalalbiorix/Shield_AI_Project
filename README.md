# 🛡️ Shield-AI: Industrial Predictive Maintenance
Shield-AI is a machine learning solution designed to predict industrial machine failures before they occur. By analyzing sensor data such as temperature, vibration, and pressure, the system provides real-time health alerts to prevent costly downtime.

# 🏗️ Project Structure
The repository is organized as follows:

  src/: Contains the production-ready source code.
  
    - data_format.py: Abstract base class defining the required data structure.
    
    - data_prep.py: Logic for generating synthetic sensor data and failure labels.
    
    - train_model.py: Pipeline to process data, train the Decision Tree, and save the model.
    
    - predict.py: API for loading the saved model and performing real-time predictions.
  
  models/: Stores the trained model file (maintenance_model.pkl).
  
  requirements.txt: Lists the Python libraries needed to run the project.

# 📊 Model Logic & Safety
The AI has learned that high Temperature (>85°C) and high Vibration (>4.0) are the primary indicators of failure. Our evaluation shows the model is highly conservative, meaning it may flag machines that are "borderline" (e.g., 3.99 vibration) to ensure maximum safety and zero missed failures.

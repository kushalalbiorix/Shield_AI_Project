# 🛡️ Shield-AI: Industrial Predictive Maintenance
Shield-AI is an advanced predictive maintenance ecosystem that leverages Real-Time Data Engineering and Machine Learning to anticipate industrial equipment failure. Version 0.2 introduces a distributed architecture using Apache Kafka and a Random Forest Classifier for multi-class risk assessment (Low, Medium, High).

## 🏗️ Project Structure
The repository is organized into specialized layers for scalability:

    data_pipeline/: The Data Engineering layer.

    producer.py: Simulates a "Digital Twin" of a machine with time-series trends and sensor noise.

    kafka_producer.py: Robust Kafka client with delivery reports and error handling.
    
    kafka_consumer.py: Real-time stream subscriber that logs and prepares data for inference.
    
    ml_engine/: The Artificial Intelligence layer.
    
    train_model.py: Automates data concatenation, normalization, and Random Forest training.
    
    predict.py: Logic for loading the model and performing real-time status classification.
    
    api_service/: The Deployment layer.
    
    main.py: FastAPI application providing endpoints for client integration.
    
    models/: Production artifacts.
    
    maintenance_model.pkl: The trained Random Forest Classifier.
    
    norm_params.pkl: Saved normalization constants to ensure consistency between training and live data.
    
    notebooks/: Research and experimental work where initial data exploration is performed.





    
          



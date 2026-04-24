# FraudScope

FraudScope is an intelligent fraud detection system that combines rule-based logic, behavioral analysis, and machine learning to identify suspicious transactions. It also visualizes transaction risk on a world map to make the results easy to understand.

Why this project matters

• Fraud detection is a core part of modern digital payments, but most systems are not transparent  
• They detect fraud, but do not explain it clearly  

This project focuses on building a system that is:

• Explainable  
• Behavior-aware  
• Context-driven  
• Visually understandable  

Instead of just detecting fraud, the goal is to show why a transaction is risky and where it is happening.

What this project implements

Rule-based detection  
• Detects high-value transactions  
• Flags unusual transaction times  
• Identifies unknown devices  

Behavioral analysis  
• Tracks user spending patterns  
• Detects deviations from normal behavior  

Context-aware analysis  
• Uses area-based logic like luxury vs normal locations  
• Flags abnormal spending based on location  

Machine learning integration  
• Uses Logistic Regression to predict fraud probability  
• Combines ML output with rule-based scoring  

Model persistence  
• Saves trained model using joblib  
• Simulates real-world ML deployment  

Geospatial visualization

• Uses a map API (Leaflet with OpenStreetMap)  
• Python generates transaction data in JSON format  
• Frontend fetches and plots it using coordinates  
<img width="500" height="300" alt="image" src="https://github.com/user-attachments/assets/574d6a58-0fcd-48d1-9e6e-eb4f94a3cd75" /> 

Color coding:  
• Red means high risk  
• Orange means medium risk  
• Green means low risk  
<img width="400" height="350" alt="image" src="https://github.com/user-attachments/assets/8b6d43d0-995d-475a-be0a-2393499c32de" />

This makes it easy to understand transaction patterns visually.

System flow

Transaction Data → Rule Engine → Behavioral Analysis → ML Model → Risk Score → JSON → Map Visualization

Tech stack

• Python (Pandas, Scikit-learn)  
• JavaScript (Leaflet.js)  
• HTML/CSS  
• JSON  
• OpenStreetMap  

How to run

python fraud_engine.py  

python -m http.server 8000  

Open in browser:  
http://localhost:8000/map.html  

Future improvements

• Integration of real-world transaction datasets  
• Data cleaning and preprocessing  
• Better feature engineering  
• API-based backend instead of static JSON  
• Real-time fraud monitoring  

Project vision

• Build a system that is not just accurate, but understandable  
• Combine rule-based logic, behavioral patterns, and machine learning  
• Use visualization to make fraud detection more meaningful  

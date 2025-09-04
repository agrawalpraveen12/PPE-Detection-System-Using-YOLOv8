# 🦺 PPE Detection using YOLOv8

This project detects **Personal Protective Equipment (PPE)** such as Hardhats, Gloves, Masks, Goggles, Safety Vests, and more using the YOLOv8 object detection model.  
It also identifies violations like **No-Helmet, No-Mask, No-Gloves** etc.

---

## 🚀 Features
- Trained YOLOv8 model for PPE detection  
- Supports **Image & Video Inference**  
- Simple **Streamlit Web App** for user-friendly interface  
- Detects multiple PPE items simultaneously  

---

## 📂 Project Structure
```
ppe-detection/
│── models/          # contains best.pt (trained YOLOv8 model)
│── app.py           # Streamlit app
│── requirements.txt # dependencies
│── outputs/         # sample output images
│── README.md        # project description
```

---

## ⚡ Installation & Setup
1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/ppe-detection.git
   cd ppe-detection
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the Streamlit app:
   ```bash
   streamlit run app.py
   ```

---

## 🖼 Sample Outputs  

Here are some example detections from our trained model:

**Detection 1**  
![Detection 1](outputs/output1.png)

**Detection 2**  
![Detection 2](outputs/output2.png)

**Detection 3**  
![Detection 3](outputs/output3.png)

**Detection 4**  
![Detection 4](outputs/output4.png)

---

## 📦 Model File
Due to GitHub file size limits (>100MB), the trained YOLOv8 model (`best.pt`) is not uploaded here.  

👉 [⬇ Download Model](https://drive.google.com/file/d/1UL5GREqhJUVhw3KB1KGP7fuzsW5vo3xc/view?usp=sharing)  

Place it inside the `models/` folder.

---

## 📓 Colab Notebook
You can explore and run the training pipeline in Google Colab:  
👉 [📒 Colab Notebook](https://drive.google.com/file/d/1UL5GREqhJUVhw3KB1KGP7fuzsW5vo3xc/view?usp=sharing)

---

## 🙌 Credits
- [📊 Dataset](https://www.kaggle.com/datasets/shlokraval/ppe-dataset-yolov8)  
- [⚡ Framework](https://github.com/ultralytics/ultralytics)  

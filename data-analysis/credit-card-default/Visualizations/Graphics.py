import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from sklearn.metrics import precision_recall_curve
# Model performans verileri
models = ['Logistic Regression', 'Random Forest', 'KNN']
metrics = ['Accuracy', 'Precision', 'Recall', 'F1-Score']
lr_scores = [0.74, 0.43, 0.61, 0.51]
rf_scores = [0.79, 0.53, 0.48, 0.50]
knn_scores = [0.67, 0.36, 0.62, 0.45]

# Radar grafiği
angles = np.linspace(0, 2*np.pi, len(metrics), endpoint=False).tolist()
angles += angles[:1]  # Kapatmak için

fig, ax = plt.subplots(figsize=(8, 8), subplot_kw={'polar': True})
ax.set_theta_offset(np.pi/2)
ax.set_theta_direction(-1)

for model, scores in zip(models, [lr_scores, rf_scores, knn_scores]):
    scores += scores[:1]  # Kapatmak için
    ax.plot(angles, scores, linewidth=2, linestyle='solid', label=model)
    ax.fill(angles, scores, alpha=0.1)

ax.set_xticks(angles[:-1])
ax.set_xticklabels(metrics)
ax.set_rlabel_position(30)
plt.yticks([0.2, 0.4, 0.6, 0.8], ["20%", "40%", "60%", "80%"], color="grey", size=10)
plt.ylim(0,1)
plt.title('Model Performans Karşılaştırması', size=15, pad=20)
plt.legend(loc='upper right')
plt.tight_layout()
plt.show()
# Confusion matrix verileri
data = {
    'Model': ['Logistic Regression', 'Logistic Regression', 'Random Forest', 'Random Forest', 'KNN', 'KNN'],
    'Metric': ['True Neg', 'False Pos', 'True Neg', 'False Pos', 'True Neg', 'False Pos'],
    'Value': [5333, 1566, 6072, 827, 4736, 2163]
}

df = pd.DataFrame(data)

# Stacked bar grafik
plt.figure(figsize=(10,6))
sns.barplot(x='Model', y='Value', hue='Metric', data=df, palette=['#2ecc71', '#e74c3c'])
plt.title('Confusion Matrix Karşılaştırması (True Neg vs False Pos)')
plt.ylabel('Örnek Sayısı')
plt.xlabel('Model')
plt.legend(title='Metrik')
plt.show()

metrics_df = pd.DataFrame({
    'Model': models,
    'Accuracy': [0.74, 0.79, 0.67],
    'Precision': [0.43, 0.53, 0.36],
    'Recall': [0.61, 0.48, 0.62],
    'F1-Score': [0.51, 0.50, 0.45]
}).set_index('Model')

# Heatmap
plt.figure(figsize=(10,6))
sns.heatmap(metrics_df, annot=True, cmap='YlGnBu', fmt='.2f', linewidths=1)
plt.title('Model Performans Metrikleri (Heatmap)')
plt.show()
# Örnek tahmin olasılıkları (gerçek veri yerine örnek)
y_true = np.random.randint(0, 2, size=1000)
y_pred_lr = np.random.rand(1000)
y_pred_rf = np.random.rand(1000)
y_pred_knn = np.random.rand(1000)

# Precision-Recall eğrileri
plt.figure(figsize=(10,6))

for model, y_pred in zip(models, [y_pred_lr, y_pred_rf, y_pred_knn]):
    precision, recall, _ = precision_recall_curve(y_true, y_pred)
    plt.plot(recall, precision, lw=2, label=model)

plt.xlabel('Recall')
plt.ylabel('Precision')
plt.title('Precision-Recall Eğrileri')
plt.legend()
plt.grid()
plt.show()

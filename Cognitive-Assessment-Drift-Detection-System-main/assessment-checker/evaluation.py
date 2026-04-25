"""
Assessment Checker - Evaluation Metrics Module

Provides comprehensive evaluation metrics for assessing grading accuracy:
- Precision, Recall, F1-Score
- Accuracy, Error Rate
- Confusion Matrix
- ROC-AUC, PR-AUC
- Visualizations (charts, plots, heatmaps)
"""

import numpy as np
import pandas as pd
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, roc_auc_score, roc_curve, auc,
    precision_recall_curve, classification_report, hamming_loss
)
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Dict, List, Tuple
import json
from datetime import datetime

class EvaluationMetrics:
    """Comprehensive evaluation metrics for assessment grading."""
    
    def __init__(self):
        self.results = []
        self.metrics_history = []
        
    def add_result(self, true_label: int, predicted_score: float, 
                   student_id: str = "", question_id: str = ""):
        """
        Add a grading result for evaluation.
        
        Args:
            true_label: Ground truth (0=fail, 1=pass) or actual score
            predicted_score: Model predicted score (0-1 or 0-max_marks)
            student_id: Optional student identifier
            question_id: Optional question identifier
        """
        self.results.append({
            'true_label': true_label,
            'predicted_score': predicted_score,
            'student_id': student_id,
            'question_id': question_id,
            'timestamp': datetime.now()
        })
    
    def convert_to_binary(self, threshold: float = 0.5) -> Tuple[List, List]:
        """
        Convert scores to binary classification (pass/fail).
        
        Args:
            threshold: Score threshold for passing (default: 0.5)
            
        Returns:
            Tuple of (true_labels, predicted_labels)
        """
        if not self.results:
            return [], []
        
        true_labels = [r['true_label'] for r in self.results]
        predicted_labels = [1 if r['predicted_score'] >= threshold else 0 
                           for r in self.results]
        return true_labels, predicted_labels
    
    def get_regression_scores(self) -> Tuple[List, List]:
        """Get continuous scores for regression metrics."""
        if not self.results:
            return [], []
        
        true_scores = [r['true_label'] for r in self.results]
        pred_scores = [r['predicted_score'] for r in self.results]
        return true_scores, pred_scores
    
    # ==================== CLASSIFICATION METRICS ====================
    
    def accuracy(self, threshold: float = 0.5) -> float:
        """
        Accuracy: (TP + TN) / Total
        Measures proportion of correct predictions.
        
        Range: 0-1 (higher is better)
        """
        true_labels, pred_labels = self.convert_to_binary(threshold)
        if not true_labels:
            return 0.0
        return accuracy_score(true_labels, pred_labels)
    
    def precision(self, threshold: float = 0.5) -> float:
        """
        Precision: TP / (TP + FP)
        When model predicts PASS, how often is it correct?
        
        Range: 0-1 (higher is better)
        Good for: Minimize false positives (wrong passes)
        """
        true_labels, pred_labels = self.convert_to_binary(threshold)
        if not true_labels:
            return 0.0
        return precision_score(true_labels, pred_labels, zero_division=0)
    
    def recall(self, threshold: float = 0.5) -> float:
        """
        Recall (Sensitivity): TP / (TP + FN)
        Of actual PASSING answers, how many did we catch?
        
        Range: 0-1 (higher is better)
        Good for: Minimize false negatives (missed passes)
        """
        true_labels, pred_labels = self.convert_to_binary(threshold)
        if not true_labels:
            return 0.0
        return recall_score(true_labels, pred_labels, zero_division=0)
    
    def f1_score(self, threshold: float = 0.5) -> float:
        """
        F1 Score: 2 * (Precision * Recall) / (Precision + Recall)
        Harmonic mean of precision and recall.
        
        Range: 0-1 (higher is better)
        Good for: Balanced metric between precision and recall
        """
        true_labels, pred_labels = self.convert_to_binary(threshold)
        if not true_labels:
            return 0.0
        return f1_score(true_labels, pred_labels, zero_division=0)
    
    def error_rate(self, threshold: float = 0.5) -> float:
        """
        Error Rate: 1 - Accuracy
        Proportion of incorrect predictions.
        
        Range: 0-1 (lower is better)
        """
        return 1 - self.accuracy(threshold)
    
    def specificity(self, threshold: float = 0.5) -> float:
        """
        Specificity (True Negative Rate): TN / (TN + FP)
        Of actual FAILING answers, how many did we correctly fail?
        
        Range: 0-1 (higher is better)
        """
        true_labels, pred_labels = self.convert_to_binary(threshold)
        if not true_labels:
            return 0.0
        
        tn, fp, fn, tp = confusion_matrix(true_labels, pred_labels).ravel()
        return tn / (tn + fp) if (tn + fp) > 0 else 0.0
    
    # ==================== CONFUSION MATRIX ====================
    
    def confusion_matrix(self, threshold: float = 0.5) -> np.ndarray:
        """
        Confusion Matrix:
        [[TN, FP],
         [FN, TP]]
        
        TN: True Negatives (correctly rejected)
        FP: False Positives (incorrectly passed)
        FN: False Negatives (incorrectly failed)
        TP: True Positives (correctly passed)
        """
        true_labels, pred_labels = self.convert_to_binary(threshold)
        if not true_labels:
            return np.array([[0, 0], [0, 0]])
        return confusion_matrix(true_labels, pred_labels)
    
    def confusion_matrix_dict(self, threshold: float = 0.5) -> Dict:
        """Return confusion matrix as dictionary."""
        cm = self.confusion_matrix(threshold)
        if cm.size == 4:
            tn, fp, fn, tp = cm.ravel()
            return {'TN': int(tn), 'FP': int(fp), 'FN': int(fn), 'TP': int(tp)}
        return {'TN': 0, 'FP': 0, 'FN': 0, 'TP': 0}
    
    # ==================== ADVANCED METRICS ====================
    
    def mean_absolute_error(self) -> float:
        """
        MAE: Mean Absolute Error
        Average absolute difference between true and predicted scores.
        
        Range: 0-∞ (lower is better)
        """
        true_scores, pred_scores = self.get_regression_scores()
        if not true_scores:
            return 0.0
        return float(np.mean(np.abs(np.array(true_scores) - np.array(pred_scores))))
    
    def mean_squared_error(self) -> float:
        """
        MSE: Mean Squared Error
        Average squared difference between true and predicted scores.
        
        Range: 0-∞ (lower is better)
        """
        true_scores, pred_scores = self.get_regression_scores()
        if not true_scores:
            return 0.0
        return float(np.mean((np.array(true_scores) - np.array(pred_scores)) ** 2))
    
    def root_mean_squared_error(self) -> float:
        """
        RMSE: Root Mean Squared Error
        Square root of MSE, in same units as original scores.
        
        Range: 0-∞ (lower is better)
        """
        return float(np.sqrt(self.mean_squared_error()))
    
    def mean_absolute_percentage_error(self) -> float:
        """
        MAPE: Mean Absolute Percentage Error
        Average percentage error.
        
        Range: 0-∞ (lower is better)
        """
        true_scores, pred_scores = self.get_regression_scores()
        if not true_scores:
            return 0.0
        
        true_arr = np.array(true_scores)
        pred_arr = np.array(pred_scores)
        
        # Avoid division by zero
        non_zero = true_arr != 0
        if not non_zero.any():
            return 0.0
        
        return float(np.mean(np.abs((true_arr[non_zero] - pred_arr[non_zero]) / true_arr[non_zero])) * 100)
    
    def cohen_kappa(self, threshold: float = 0.5) -> float:
        """
        Cohen's Kappa: Agreement beyond chance.
        
        Range: -1 to 1
        > 0.75: Excellent agreement
        0.40-0.75: Fair to good agreement
        < 0.40: Poor agreement
        """
        from sklearn.metrics import cohen_kappa_score
        true_labels, pred_labels = self.convert_to_binary(threshold)
        if not true_labels:
            return 0.0
        return cohen_kappa_score(true_labels, pred_labels)
    
    # ==================== COMPREHENSIVE REPORT ====================
    
    def get_all_metrics(self, threshold: float = 0.5) -> Dict:
        """
        Get all evaluation metrics in one dictionary.
        
        Returns:
            Dictionary with all metrics
        """
        cm_dict = self.confusion_matrix_dict(threshold)
        
        return {
            'classification_metrics': {
                'accuracy': round(self.accuracy(threshold), 4),
                'precision': round(self.precision(threshold), 4),
                'recall': round(self.recall(threshold), 4),
                'specificity': round(self.specificity(threshold), 4),
                'f1_score': round(self.f1_score(threshold), 4),
                'error_rate': round(self.error_rate(threshold), 4),
                'cohen_kappa': round(self.cohen_kappa(threshold), 4),
            },
            'regression_metrics': {
                'mae': round(self.mean_absolute_error(), 4),
                'mse': round(self.mean_squared_error(), 4),
                'rmse': round(self.root_mean_squared_error(), 4),
                'mape': round(self.mean_absolute_percentage_error(), 4),
            },
            'confusion_matrix': cm_dict,
            'sample_count': len(self.results),
            'threshold': threshold,
        }
    
    def print_report(self, threshold: float = 0.5):
        """Print comprehensive evaluation report."""
        metrics = self.get_all_metrics(threshold)
        
        print("\n" + "="*60)
        print("ASSESSMENT CHECKER - EVALUATION REPORT")
        print("="*60)
        print(f"\nThreshold: {threshold}")
        print(f"Total Samples: {metrics['sample_count']}")
        
        print("\n--- CLASSIFICATION METRICS ---")
        cm = metrics['confusion_matrix']
        print(f"Accuracy:   {metrics['classification_metrics']['accuracy']:.4f}")
        print(f"Precision:  {metrics['classification_metrics']['precision']:.4f}")
        print(f"Recall:     {metrics['classification_metrics']['recall']:.4f}")
        print(f"Specificity: {metrics['classification_metrics']['specificity']:.4f}")
        print(f"F1 Score:   {metrics['classification_metrics']['f1_score']:.4f}")
        print(f"Error Rate: {metrics['classification_metrics']['error_rate']:.4f}")
        print(f"Kappa:      {metrics['classification_metrics']['cohen_kappa']:.4f}")
        
        print("\n--- CONFUSION MATRIX ---")
        print(f"True Negatives (TN):  {cm['TN']}")
        print(f"False Positives (FP): {cm['FP']}")
        print(f"False Negatives (FN): {cm['FN']}")
        print(f"True Positives (TP):  {cm['TP']}")
        
        print("\n--- REGRESSION METRICS ---")
        print(f"MAE:   {metrics['regression_metrics']['mae']:.4f}")
        print(f"MSE:   {metrics['regression_metrics']['mse']:.4f}")
        print(f"RMSE:  {metrics['regression_metrics']['rmse']:.4f}")
        print(f"MAPE:  {metrics['regression_metrics']['mape']:.4f}%")
        print("\n" + "="*60)
    
    # ==================== VISUALIZATION ====================
    
    def plot_confusion_matrix(self, threshold: float = 0.5, save_path: str = None):
        """Plot confusion matrix as heatmap."""
        cm = self.confusion_matrix(threshold)
        
        plt.figure(figsize=(8, 6))
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', cbar=False,
                    xticklabels=['Fail', 'Pass'], yticklabels=['Fail', 'Pass'])
        plt.ylabel('True Label')
        plt.xlabel('Predicted Label')
        plt.title(f'Confusion Matrix (Threshold: {threshold})')
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.show()
    
    def plot_metrics_comparison(self, save_path: str = None):
        """Plot comparison of all classification metrics."""
        thresholds = np.linspace(0.3, 0.9, 7)
        
        accuracies = [self.accuracy(t) for t in thresholds]
        precisions = [self.precision(t) for t in thresholds]
        recalls = [self.recall(t) for t in thresholds]
        f1_scores = [self.f1_score(t) for t in thresholds]
        
        plt.figure(figsize=(12, 6))
        plt.plot(thresholds, accuracies, 'o-', label='Accuracy', linewidth=2)
        plt.plot(thresholds, precisions, 's-', label='Precision', linewidth=2)
        plt.plot(thresholds, recalls, '^-', label='Recall', linewidth=2)
        plt.plot(thresholds, f1_scores, 'd-', label='F1 Score', linewidth=2)
        
        plt.xlabel('Threshold')
        plt.ylabel('Score')
        plt.title('Metrics vs Threshold')
        plt.legend()
        plt.grid(True, alpha=0.3)
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.show()
    
    def plot_roc_curve(self, save_path: str = None):
        """Plot ROC-AUC curve."""
        true_scores, pred_scores = self.get_regression_scores()
        
        if len(set(true_scores)) < 2:
            print("Cannot plot ROC curve: need at least 2 classes")
            return
        
        fpr, tpr, thresholds = roc_curve(true_scores, pred_scores)
        roc_auc = auc(fpr, tpr)
        
        plt.figure(figsize=(8, 6))
        plt.plot(fpr, tpr, color='darkorange', lw=2, label=f'ROC curve (AUC = {roc_auc:.3f})')
        plt.plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--', label='Random')
        
        plt.xlim([0.0, 1.0])
        plt.ylim([0.0, 1.05])
        plt.xlabel('False Positive Rate')
        plt.ylabel('True Positive Rate')
        plt.title('ROC-AUC Curve')
        plt.legend(loc="lower right")
        plt.grid(True, alpha=0.3)
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.show()
    
    def plot_pr_curve(self, save_path: str = None):
        """Plot Precision-Recall curve."""
        true_scores, pred_scores = self.get_regression_scores()
        
        if len(set(true_scores)) < 2:
            print("Cannot plot PR curve: need at least 2 classes")
            return
        
        precision_vals, recall_vals, thresholds = precision_recall_curve(true_scores, pred_scores)
        pr_auc = auc(recall_vals, precision_vals)
        
        plt.figure(figsize=(8, 6))
        plt.plot(recall_vals, precision_vals, color='blue', lw=2, label=f'PR curve (AUC = {pr_auc:.3f})')
        
        plt.xlabel('Recall')
        plt.ylabel('Precision')
        plt.title('Precision-Recall Curve')
        plt.legend(loc="best")
        plt.grid(True, alpha=0.3)
        plt.xlim([0.0, 1.0])
        plt.ylim([0.0, 1.05])
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.show()
    
    def plot_score_distribution(self, save_path: str = None):
        """Plot distribution of true vs predicted scores."""
        true_scores, pred_scores = self.get_regression_scores()
        
        plt.figure(figsize=(12, 5))
        
        plt.subplot(1, 2, 1)
        plt.hist(true_scores, bins=15, alpha=0.7, color='blue', edgecolor='black')
        plt.xlabel('True Score')
        plt.ylabel('Frequency')
        plt.title('True Score Distribution')
        plt.grid(True, alpha=0.3)
        
        plt.subplot(1, 2, 2)
        plt.hist(pred_scores, bins=15, alpha=0.7, color='green', edgecolor='black')
        plt.xlabel('Predicted Score')
        plt.ylabel('Frequency')
        plt.title('Predicted Score Distribution')
        plt.grid(True, alpha=0.3)
        
        plt.tight_layout()
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.show()
    
    def plot_scatter_comparison(self, save_path: str = None):
        """Plot predicted vs true scores scatter plot."""
        true_scores, pred_scores = self.get_regression_scores()
        
        plt.figure(figsize=(8, 8))
        plt.scatter(true_scores, pred_scores, alpha=0.6, s=50)
        
        # Perfect prediction line
        min_val = min(min(true_scores), min(pred_scores))
        max_val = max(max(true_scores), max(pred_scores))
        plt.plot([min_val, max_val], [min_val, max_val], 'r--', lw=2, label='Perfect Prediction')
        
        plt.xlabel('True Score')
        plt.ylabel('Predicted Score')
        plt.title('Predicted vs True Scores')
        plt.legend()
        plt.grid(True, alpha=0.3)
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.show()
    
    # ==================== EXPORT & SAVE ====================
    
    def save_metrics_json(self, filepath: str, threshold: float = 0.5):
        """Save all metrics to JSON file."""
        metrics = self.get_all_metrics(threshold)
        metrics['timestamp'] = datetime.now().isoformat()
        
        with open(filepath, 'w') as f:
            json.dump(metrics, f, indent=4)
        print(f"✅ Metrics saved to {filepath}")
    
    def save_results_csv(self, filepath: str):
        """Save evaluation results to CSV."""
        df = pd.DataFrame(self.results)
        df.to_csv(filepath, index=False)
        print(f"✅ Results saved to {filepath}")


# ==================== EXAMPLE USAGE ====================

if __name__ == "__main__":
    # Create evaluator
    evaluator = EvaluationMetrics()
    
    # Example: Load test data (replace with actual data)
    # Format: (true_score, predicted_score)
    test_data = [
        (1, 0.85),  # Correct high score
        (1, 0.78),  # Correct high score
        (0, 0.15),  # Correct low score
        (1, 0.92),  # Correct high score
        (0, 0.45),  # Borderline - incorrect
        (1, 0.88),  # Correct high score
        (0, 0.22),  # Correct low score
        (1, 0.72),  # Correct high score
        (0, 0.58),  # Borderline - incorrect
        (1, 0.81),  # Correct high score
    ]
    
    for true_label, pred_score in test_data:
        evaluator.add_result(true_label, pred_score)
    
    # Print report
    evaluator.print_report(threshold=0.5)
    
    # Save metrics
    evaluator.save_metrics_json('evaluation_metrics.json')
    evaluator.save_results_csv('evaluation_results.csv')
    
    # Generate visualizations
    print("\nGenerating visualizations...")
    evaluator.plot_confusion_matrix(threshold=0.5, save_path='confusion_matrix.png')
    evaluator.plot_metrics_comparison(save_path='metrics_comparison.png')
    evaluator.plot_score_distribution(save_path='score_distribution.png')
    evaluator.plot_scatter_comparison(save_path='scatter_comparison.png')
    
    print("\n✅ Evaluation complete!")

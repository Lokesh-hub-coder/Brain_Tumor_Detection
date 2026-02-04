import os
import json
import torch
import torch.nn as nn
import torch.optim as optim
from dataset import get_dataloaders, generate_dummy_data
from model import SimpleCNN

# Configuration
DATA_DIR = "../../data"
MODEL_SAVE_PATH = "../model/brain_tumor_model.pth"
HISTORY_SAVE_PATH = "../model/training_history.json"
BATCH_SIZE = 32
EPOCHS = 10
LR = 0.001

def train():
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Using device: {device}")

    # Ensure data
    if not os.path.exists(DATA_DIR) or not os.listdir(DATA_DIR):
        print("Data directory missing. Generating dummy data...")
        generate_dummy_data(DATA_DIR)

    # Data Loaders
    train_loader, val_loader = get_dataloaders(DATA_DIR, batch_size=BATCH_SIZE)

    # Model
    model = SimpleCNN().to(device)
    
    # Loss and Optimizer
    criterion = nn.BCELoss()
    optimizer = optim.Adam(model.parameters(), lr=LR)

    history = {'accuracy': [], 'val_accuracy': [], 'loss': [], 'val_loss': []}

    print("Starting training...")
    for epoch in range(EPOCHS):
        # Training Phase
        model.train()
        running_loss = 0.0
        correct = 0
        total = 0
        
        for inputs, labels in train_loader:
            inputs, labels = inputs.to(device), labels.to(device).unsqueeze(1)
            
            optimizer.zero_grad()
            outputs = model(inputs)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()
            
            running_loss += loss.item() * inputs.size(0)
            predicted = (outputs > 0.5).float()
            total += labels.size(0)
            correct += (predicted == labels).sum().item()
            
        epoch_loss = running_loss / len(train_loader.dataset)
        epoch_acc = correct / total
        
        # Validation Phase
        model.eval()
        val_loss = 0.0
        val_correct = 0
        val_total = 0
        
        with torch.no_grad():
            for inputs, labels in val_loader:
                inputs, labels = inputs.to(device), labels.to(device).unsqueeze(1)
                outputs = model(inputs)
                loss = criterion(outputs, labels)
                
                val_loss += loss.item() * inputs.size(0)
                predicted = (outputs > 0.5).float()
                val_total += labels.size(0)
                val_correct += (predicted == labels).sum().item()
                
        val_epoch_loss = val_loss / len(val_loader.dataset)
        val_epoch_acc = val_correct / val_total
        
        print(f"Epoch {epoch+1}/{EPOCHS} - "
              f"Loss: {epoch_loss:.4f}, Acc: {epoch_acc:.4f} - "
              f"Val Loss: {val_epoch_loss:.4f}, Val Acc: {val_epoch_acc:.4f}")
        
        history['loss'].append(epoch_loss)
        history['accuracy'].append(epoch_acc)
        history['val_loss'].append(val_epoch_loss)
        history['val_accuracy'].append(val_epoch_acc)

    # Save Model
    if not os.path.exists("../model"):
        os.makedirs("../model")
    torch.save(model.state_dict(), MODEL_SAVE_PATH)
    print(f"Model saved to {MODEL_SAVE_PATH}")

    # Save History
    with open(HISTORY_SAVE_PATH, 'w') as f:
        json.dump(history, f)
    print(f"History saved to {HISTORY_SAVE_PATH}")

if __name__ == "__main__":
    train()

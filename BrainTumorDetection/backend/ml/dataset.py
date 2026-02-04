import os
import cv2
import glob
import torch
from torch.utils.data import Dataset, DataLoader
from torchvision import transforms
from PIL import Image
import numpy as np

IMG_SIZE = (128, 128)

def get_transforms(phase='train'):
    if phase == 'train':
        return transforms.Compose([
            transforms.Resize(IMG_SIZE),
            transforms.RandomHorizontalFlip(),
            transforms.RandomRotation(10),
            transforms.ToTensor(), # Converts to [0, 1]
        ])
    else:
        return transforms.Compose([
            transforms.Resize(IMG_SIZE),
            transforms.ToTensor(),
        ])

class BrainTumorDataset(Dataset):
    def __init__(self, root_dir, phase='train'):
        """
        Args:
            root_dir (string): Directory with all the images.
            phase (string): 'train' or 'val'
        """
        self.root_dir = os.path.join(root_dir, phase)
        self.files = []
        self.labels = []
        self.transform = get_transforms(phase)
        
        # Expecting structure: root/train/yes, root/train/no
        for label in ['yes', 'no']:
            class_dir = os.path.join(self.root_dir, label)
            if not os.path.exists(class_dir):
                continue
                
            y = 1.0 if label == 'yes' else 0.0
            for img_file in glob.glob(os.path.join(class_dir, "*.*")):
                self.files.append(img_file)
                self.labels.append(y)
    
    def __len__(self):
        return len(self.files)
    
    def __getitem__(self, idx):
        img_path = self.files[idx]
        image = Image.open(img_path).convert('RGB')
        label = torch.tensor(self.labels[idx], dtype=torch.float32)
        
        if self.transform:
            image = self.transform(image)
            
        return image, label

def get_dataloaders(data_dir, batch_size=32):
    train_ds = BrainTumorDataset(data_dir, phase='train')
    val_ds = BrainTumorDataset(data_dir, phase='val')
    
    train_loader = DataLoader(train_ds, batch_size=batch_size, shuffle=True)
    val_loader = DataLoader(val_ds, batch_size=batch_size, shuffle=False)
    
    return train_loader, val_loader

def generate_dummy_data(base_dir="data"):
    """
    Generates a dummy dataset structure for testing the pipeline.
    """
    subsets = ['train', 'val']
    classes = ['yes', 'no']
    
    if not os.path.exists(base_dir):
        os.makedirs(base_dir)

    for subset in subsets:
        for cls in classes:
            dir_path = os.path.join(base_dir, subset, cls)
            os.makedirs(dir_path, exist_ok=True)
            
            # Generate 5 dummy images per class
            for i in range(5):
                img_array = np.random.randint(0, 255, (128, 128, 3), dtype=np.uint8)
                img = Image.fromarray(img_array)
                img.save(os.path.join(dir_path, f"dummy_{i}.jpg"))
                
    print(f"Dummy dataset generated at {os.path.abspath(base_dir)}")

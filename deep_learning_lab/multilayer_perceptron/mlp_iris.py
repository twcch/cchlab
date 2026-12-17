import torch
import torch.nn as nn

from torch.utils.data import TensorDataset, DataLoader
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler


class MLP(nn.Module):
    def __init__(self, input_dim, hidden_dim, output_dim):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(input_dim, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, output_dim)
        )
        
    def forward(self, x):
        return self.net(x)


if __name__ == '__main__':
    SEED = 42
    torch.manual_seed(SEED)
    
    device = torch.accelerator.current_accelerator(check_available=True)
    if device is None:
        device = torch.device('cpu')
    print(f'Using device: {device}')
    
    iris = load_iris()
    X, y = iris.data, iris.target
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=SEED, stratify=y)
    
    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)
    
    X_train = torch.tensor(X_train, dtype=torch.float32)
    X_test = torch.tensor(X_test, dtype=torch.float32)
    y_train = torch.tensor(y_train, dtype=torch.long)
    y_test = torch.tensor(y_test, dtype=torch.long)
    
    train_dataset = TensorDataset(X_train, y_train)
    train_loader = DataLoader(train_dataset, batch_size=16, shuffle=True)
    
    model = MLP(input_dim=4, hidden_dim=32, output_dim=3).to(device)
    criterion = nn.CrossEntropyLoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=0.001)

    EPOCHS = 100
    for epoch in range(EPOCHS):
        model.train()
        total_loss = 0.0
        
        for xb, yb in train_loader:
            xb, yb = xb.to(device), yb.to(device)
            optimizer.zero_grad()
            outputs = model(xb)
            loss = criterion(outputs, yb)
            loss.backward()
            optimizer.step()
            
            total_loss += loss.item() * xb.size(0)
        
        avg_loss = total_loss / len(train_dataset)
        
        if (epoch + 1) % 10 == 0:
            print(f'Epoch: {epoch+1:3d}, Loss: {avg_loss:.4f}')
    
    model.eval()
    with torch.no_grad():
        logits = model(X_test.to(device))
        predictions = torch.argmax(logits, dim=-1).cpu()
        accuracy = (predictions == y_test).float().mean().item()
    
    print(f'Test accuracy: {accuracy:.4f}')

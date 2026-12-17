import torch
import torch.nn as nn
from torch.utils.data import TensorDataset, DataLoader
from sklearn.datasets import load_diabetes
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_squared_error, root_mean_squared_error, r2_score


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
    
    diabetes = load_diabetes()
    X, y = diabetes.data, diabetes.target
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=SEED, shuffle=True)
    
    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)
    
    X_train = torch.tensor(X_train, dtype=torch.float32)    
    X_test = torch.tensor(X_test, dtype=torch.float32)
    y_train = torch.tensor(y_train, dtype=torch.float32).unsqueeze(1)
    y_test = torch.tensor(y_test, dtype=torch.float32).unsqueeze(1)
    
    train_dataset = TensorDataset(X_train, y_train)
    train_loader = DataLoader(train_dataset, batch_size=64, shuffle=True)
    
    model = MLP(input_dim=X_train.shape[1], hidden_dim=64, output_dim=1).to(device)
    criterion = nn.MSELoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=0.001)
    
    EPOCHS = 1000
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
        preds = model(X_test.to(device)).cpu()
        mse = criterion(preds, y_test).item()
        
    print(f'Test MSE: {mse:.2f} | Test RMSE: {mse ** 0.5:.2f} | R²: {r2_score(y_test.numpy(), preds.numpy()):.3f}')

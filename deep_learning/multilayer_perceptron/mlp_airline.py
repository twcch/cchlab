import numpy as np
import torch
import torch.nn as nn
from torch.utils.data import TensorDataset, DataLoader
from sktime.datasets import load_airline
from sktime.forecasting.model_selection import temporal_train_test_split
from sktime.performance_metrics.forecasting import mean_absolute_percentage_error
from sklearn.preprocessing import StandardScaler


def make_windows(series, window, horizon):
    X, Y = [], []
    for i in range(window, len(series) - horizon + 1):
        X.append(series[i - window:i])
        Y.append(series[i:i + horizon])
    return np.array(X), np.array(Y)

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
    
    device = torch.accelerator.current_accelerator() if torch.accelerator.is_available() else torch.device('cpu')
    print(f'Using device: {device}')
    
    y = load_airline()
    y_train, y_test = temporal_train_test_split(y, test_size=36)  # 最後 3 年當測試
    forcasting_horizon = list(range(1, len(y_test) + 1))  # 預測未來 1~36 個月
    HORIZON = len(forcasting_horizon)
    
    scaler = StandardScaler()
    y_train_scaled = scaler.fit_transform(y_train.to_numpy().reshape(-1, 1)).ravel()
    
    WINDOW = 12

    X_train, Y_train = make_windows(y_train_scaled, WINDOW, HORIZON)
    print(f'X_train: {X_train.shape}, Y_train: {Y_train.shape}')
    
    X_train = torch.tensor(X_train, dtype=torch.float32)
    Y_train = torch.tensor(Y_train, dtype=torch.float32)
    
    dataset = TensorDataset(X_train, Y_train)
    loader = DataLoader(dataset, batch_size=16, shuffle=True)

    model = MLP(input_dim=WINDOW, hidden_dim=64, output_dim=len(forcasting_horizon)).to(device)
    criterion = nn.MSELoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=1e-3)

    EPOCHS = 1000
    for epoch in range(1, EPOCHS + 1):
        model.train()
        total_loss = 0.0
        
        for xb, yb in loader:
            xb, yb = xb.to(device), yb.to(device)
            optimizer.zero_grad()
            outputs = model(xb)
            loss = criterion(outputs, yb)
            loss.backward()
            optimizer.step()
            
            total_loss += loss.item() * len(xb)
            
        if epoch % 50 == 0:
            print(f'epoch {epoch:3d}, loss: {total_loss / len(dataset):.4f}')
    
    model.eval()
    with torch.no_grad():
        x_last = torch.tensor(y_train_scaled[-WINDOW:], dtype=torch.float32).unsqueeze(0).to(device)
        pred_scaled = model(x_last).cpu().numpy().ravel()
        
    y_pred = scaler.inverse_transform(pred_scaled.reshape(-1, 1)).ravel()   # 轉回旅客數
    print(f'MAPE: {mean_absolute_percentage_error(y_test.to_numpy(), y_pred):.4f}')

import torch.nn as nn


class MLP(nn.Module):
    def __init__(self, input_dim, hidden_dim, output_dim):
        super().__init__()
        self.flatten = nn.Flatten()
        self.linear1 = nn.Linear(input_dim, hidden_dim)
        self.linear2 = nn.Linear(hidden_dim, hidden_dim)
        self.linear3 = nn.Linear(hidden_dim, output_dim)
        self.relu = nn.ReLU()

    def forward(self, x):
        x = self.flatten(x)  # [batch, ...] -> [batch, input_dim]
        x = self.relu(self.linear1(x))  # [batch, hidden_dim]
        x = self.relu(self.linear2(x))  # [batch, hidden_dim]
        x = self.linear3(x)  # [batch, output_dim]，輸出 logits

        return x


if __name__ == "__main__":
    pass

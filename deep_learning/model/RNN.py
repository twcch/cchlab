import torch
import torch.nn as nn


class RNN(nn.Module):
    def __init__(self, input_dim, hidden_dim, num_layers, output_dim):
        super().__init__()
        self.rnn = (
            nn.RNN(
                input_size=input_dim,
                hidden_size=hidden_dim,
                num_layers=num_layers,
                batch_first=True,
            ),
        )
        self.head = nn.Linear(hidden_dim, output_dim)

    def forward(self, x):  # x: (batch, seq_len, input_size)
        out, _ = self.rnn(x)  # out: (batch, seq_len, hidden_size)
        return self.head(out[:, -1])  # 只取最後一個 time step -> (batch, output_size)


class BiRNN(nn.Module):
    def __init__(self, input_dim, hidden_dim, num_layers, output_dim):
        super().__init__()
        self.rnn = nn.RNN(
            input_size=input_dim,
            hidden_size=hidden_dim,
            num_layers=num_layers,
            batch_first=True,
            bidirectional=True,
        )
        self.head = nn.Linear(hidden_dim, output_dim)

    def forward(self, x):  # x: (batch, seq_len, input_size)
        _, h_n = self.rnn(x)  # h_n: (num_layers, hatch, hidden_size)
        last = torch.cat(
            [h_n[-1], h_n[-1]], dim=-1
        )  # 最後一層的 forward / backward 最終狀態
        return self.head(last)  # (batch, output_size)


if __name__ == "__main__":
    pass

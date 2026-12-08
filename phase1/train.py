import torch
import torch.nn as nn
from neural_network import ChessNet
from make_data import make_data

X, y = make_data(5000)

model = ChessNet()
loss_fn = nn.MSELoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)

for epoch in range(100):
    prediction = model(X)              # 1. network guesses the scores
    loss = loss_fn(prediction, y)      # 2. how wrong is it?
    optimizer.zero_grad()              # 3. clear old corrections
    loss.backward()                    # 4. work out what to fix
    optimizer.step()                   # 5. fix it a little

    if epoch % 10 == 0:
        print(epoch, loss.item())

torch.save(model.state_dict(), "chess_model.pt")
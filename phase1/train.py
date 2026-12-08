import torch
import torch.nn as nn
from neural_network import ChessNet
from make_data import make_data
X,y=torch.load('data.pt')
X = torch.stack(X)
y = torch.tensor(y, dtype=torch.float32).unsqueeze(1)
#
# w = torch.tensor([1, 3, 3, 5, 9, 0, -1, -3, -3, -5, -9, 0], dtype=torch.float32)
# w = w.repeat_interleave(64)              # one weight per box, 768 in total
# check = X @ w                            # material computed straight from the 768 boxes
# diff = (check - y.squeeze()).abs()
#
# print("mismatch on first 7000:", diff[:7000].max().item())
# print("mismatch on the rest:  ", diff[7000:].max().item())
#X, y = make_data(30000) #to create new data
print(type(X), type(y))

X_train, y_train = X[:27000], y[:27000]
X_val, y_val = X[27000:], y[27000:]
print("labels: min", y.min().item(), "max", y.max().item(), "std", y.std().item())

model = ChessNet()
loss_fn = nn.MSELoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.01)

for epoch in range(1500):
    prediction = model(X_train)              # 1. network guesses the scores
    loss = loss_fn(prediction, y_train)      # 2. how wrong is it?
    optimizer.zero_grad()              # 3. clear old corrections
    loss.backward()                    # 4. work out what to fix
    optimizer.step()                   # 5. fix it a little

    if epoch % 100 == 0:
        with torch.no_grad():
            val_loss = loss_fn(model(X_val), y_val)
        print(epoch, "train:", loss.item(), "val:", val_loss.item())

torch.save(model.state_dict(), "chess_model.pt")


for i in range(5):
    print("real:", y[i].item(), " model guessed:", model(X[i]).item())

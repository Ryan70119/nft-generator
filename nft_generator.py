import random

background = ["Blue", "Red", "Purple"]
eyes = ["Normal", "Laser", "Robot"]
hat = ["Cap", "Crown", "None"]

print("=== NFT Generator ===")

for i in range(10):

    nft = {
        "Background": random.choice(background),
        "Eyes": random.choice(eyes),
        "Hat": random.choice(hat)
    }

    print("NFT", i + 1, nft)

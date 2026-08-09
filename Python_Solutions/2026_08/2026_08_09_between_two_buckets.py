def mix_paint(bucket1, bucket2):
    mixed_color = []

    for i in range(3):
        channel1 = [bucket1["color"][i], bucket1["fullness"]]
        channel2 = [bucket2["color"][i], bucket2["fullness"]]
        mixed_channel = 0

        if channel1[1] >= channel2[1]:
            coeff = channel1[1] / channel2[1]
            mixed_channel = round((channel1[0] * coeff + channel2[0]) / (1 + coeff))
        elif channel2[1] > channel1[1]:
            coeff = channel2[1] / channel1[1]
            mixed_channel = round((channel2[0] * coeff + channel1[0]) / (1 + coeff))

        mixed_color.append(mixed_channel)

    return mixed_color

# print(mix_paint({"color": [250, 250, 250], "fullness": 50}, {"color": [0, 0, 0], "fullness": 50}))
# print(mix_paint({"color": [250, 250, 250], "fullness": 80}, {"color": [0, 0, 0], "fullness": 20}))
# print(mix_paint({"color": [100, 150, 200], "fullness": 30}, {"color": [100, 150, 200], "fullness": 70}))
# print(mix_paint({"color": [143, 143, 101], "fullness": 45}, {"color": [100, 204, 204], "fullness": 90}))
# print(mix_paint({"color": [15, 134, 249], "fullness": 29}, {"color": [97, 178, 55], "fullness": 54}))
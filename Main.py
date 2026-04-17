from Curve_draw import audio_to_curve
import matplotlib.pyplot as plt

x1, y1 = audio_to_curve("data/U_Weren't_Here_I_Really_Miss_You.mp3")
x2, y2 = audio_to_curve("data/Daft_Punk_Voyager.mp3")

plt.figure()

plt.plot(x1, y1, color="red")
plt.plot(x2, y2, color="black")

ax = plt.gca()
ax.set_aspect('equal')

ax.spines['left'].set_position('zero')
ax.spines['bottom'].set_position('zero')
ax.spines['right'].set_color('none')
ax.spines['top'].set_color('none')

ax.set_xticks([])
ax.set_yticks([])

plt.legend()
plt.grid()
plt.show()
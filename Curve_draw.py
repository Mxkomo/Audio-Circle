import numpy as np
import librosa
from scipy.interpolate import make_interp_spline

def audio_to_curve(path, N=50, R=2, k=4, power=2):
    """
    Load an audio file and convert it into a normalized RMS curve
    resampled to a fixed number of points.

    The function computes the RMS (Root Mean Square) energy of the signal,
    normalizes it, and downsamples it to N points using linear interpolation.

    The signal is non-linearly amplified using a power function to enhance peaks.
    The curve is mapped onto polar coordinates to create a radial deformation:
        * theta represents evenly spaced angles around a circle
        * r represents the radius modulated by the audio signal

    To ensure continuity of the shape:
        * The first point is appended at the end (angle = 2π)
        * A cubic spline interpolation is applied to obtain a smooth closed curve

    Finally, the polar coordinates are converted to Cartesian coordinates.

    :param path: location of the file
    :param N: number of values inside the curve
    :param R: variable of the radius, circle size
    :param k: variable of the radius, control deformation amplitude
    :param power: emphasis of the data
    :return: x, y
    """
    audio, sr = librosa.load(path, sr=None)

    rms = librosa.feature.rms(y=audio)[0]
    rms = rms / np.max(rms)

    data = np.interp(
        np.linspace(0, len(rms), N),
        np.arange(len(rms)),
        rms
    )

    data = data ** power

    theta = np.linspace(0, 2 * np.pi, N, endpoint=False)
    r = R + k * data

    theta_ext = np.append(theta, 2 * np.pi)
    r_ext = np.append(r, r[0])

    theta_smooth = np.linspace(0, 2 * np.pi, 1500)
    spline = make_interp_spline(theta_ext, r_ext, k=3)
    r_smooth = spline(theta_smooth)

    x = r_smooth * np.cos(theta_smooth)
    y = r_smooth * np.sin(theta_smooth)

    return x, y

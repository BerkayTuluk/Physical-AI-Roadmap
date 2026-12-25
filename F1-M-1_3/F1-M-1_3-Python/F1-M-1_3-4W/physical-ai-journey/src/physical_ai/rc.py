import math

import numpy as np


def voltage(t, v0, tau):
    """
    Bu fonksiyon, kondansatörün belirli bir zaman (t) geçtikten sonra,
      üzerinde kalan gerilimi hesaplar.
    t: zaman (saniye cinsinden)
    v0: baslangic gerilimi (V)
    tau: Zaman sabiti: τ = R * C (saniye)
    return: t anındaki kondansatör gerilimi (volt cinsinden)
    """
    return v0 * np.exp(-t / tau)


def half_life(tau):
    """
    Bu fonksiyon, kondansatörün geriliminin başlangıç
    değerinin yarısına düşmesi için gereken süreyi hesaplar.
    tau: Zaman sabiti: τ = R * C (saniye)
    return saniye
    """
    return tau * math.log(2)

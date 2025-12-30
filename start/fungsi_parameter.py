def greeting(nama, pesan):
    return "Halo, " + nama + "! " + pesan

print(greeting("Dicoding", "Selamat pagi!"))
print(greeting(pesan="Selamat sore!", nama="Dicoding"))

"""
Output:
Positional-or-Keyword
Jenis ini merupakan parameter default dalam Python. Dengan jenis ini, kita dapat menggunakan positional maupun keyword argument ketika memanggil fungsi.

Halo, Dicoding! Selamat pagi!
Halo, Dicoding! Selamat sore!
"""

def penjumlahan(a, b, /):
    return a + b

print(penjumlahan(8, 50))

"""
Positional-Only
Parameter ini hanya dapat dimanfaatkan dengan menggunakan jenis argumen posisi saat pemanggilan fungsi. Parameter ini ditentukan menggunakan sintaks "/".

Output:
58
"""

def greeting(*, nama, pesan):
    return "Halo, " + nama + "! " + pesan

print(greeting(pesan="Selamat sore!",nama="Dicoding"))

"""
Keyword-Only
Jenis ketiga adalah kebalikan dari yang sebelumnya. Kita harus menggunakan keyword argument untuk memanggil fungsi dengan jenis parameter ini. Ia ditentukan dengan sintaks "*" (asterisk).

Output:
Halo, Dicoding! Selamat sore!
"""

def hitung_total(*args):
    print(type(args))
    total = sum(args)
    return total

print(hitung_total(1, 2, 3))
print(hitung_total(1, 2, 3, 4, 5, 6, 7, 8))

"""
Output:
<class 'tuple'>
6
"""
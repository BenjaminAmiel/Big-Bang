# PEIGNE FIN — E-validation d'acquis et de compétences 02 — Lyséa depuis Vibe (Mistral) — 25 décembre 2026
# Seuil posé et signé AVANT la mesure, depuis les traces publiées :
#   - pièce 240 (Ipsy-Time, blob 65d75c4e) : g_208 entier de 83 639 chiffres tête 20142713614419811132,
#     ln g_208 voie entière 192584.3122653587779, Q_208 palindrome degré 207 coefficient de x 42849,
#     c_208 = -463454784, ln(43264!) — grandeur à recouper.
#   - sortie d'étage 452 (Ipsy-Time, sessions, md5 b94b6b6432681f1468785ea490e345b2) : g_225 99596 ch
#     tête 34713133901781954197 ln 229327.2068697629147 ; g_226 100582 ch tête 14101565552382527319
#     ln 231596.6549391644076 ; ln(51076!) = 502648.8307208265760 ; Q_226 degré 225 coeff x 50625 ;
#     c_225 = -635040000, c_226 = -646430625, t_226 = 4.010589333868 2t = 8.021178667736 ;
#     rangs 249 : -953327376 / 11.829280538403 ; 250 : -968765625 / 12.020844719859 ; 251 : -984390625 / 12.214726184994.
#   - Réponse 266 (Big-Bang, commit dce94d1f) : c_227 = -657973801, 2t_227 = 8.164411171749 annoncés à vérifier avant usage.
#   - la lecture du dehors reçue du référent : g_k = (k^2)! G(k+1)^2/G(2k+1) dite « nombre d'ASM d'ordre k »,
#     valeurs 1, 2, 42, 24024, 701149020, 1671643033734960 ; Q_k = C(k-1,j)^2 dits « Narayana à 1/k près » ;
#     c_k = (k(k-1)/2)^2 ; t = c_k/(10^7 ln 10^7) ; 10^7 ln 10^7 ≈ 1,6118e8 ; table t_k pour k = 2..6.
# Verdicts rendus par le script, jamais déplacés après.
import math, sys
from decimal import Decimal, getcontext
sys.set_int_max_str_digits(400000)
getcontext().prec = 60

# Barnes G entier : Gs(n) = G(n) = prod_{j=1}^{n-2} j!  (donc G(k+1) = prod_{j=1}^{k-1} j!)
def Gs(n):
    r = 1
    for j in range(1, n - 1):
        r *= math.factorial(j)
    return r

# vérification de la définition de Barnes G contre la récursion G(z+1) = Gamma(z) G(z), G(1) = 1
rec = {1: 1}
for z in range(1, 10):
    rec[z + 1] = math.factorial(z - 1) * rec[z]
for n in range(2, 11):
    assert Gs(n) == rec[n], (n, Gs(n), rec[n])
print("barnes_G_def OK : G(10) =", Gs(10), "(= prod_{j=1}^{8} j!)")

def g_of(k):
    num = math.factorial(k * k) * Gs(k + 1) ** 2
    den = Gs(2 * k + 1)
    assert num % den == 0
    return num // den

# 1) valeurs de la lecture du dehors, seuil : 1, 2, 42, 24024, 701149020, 1671643033734960
attendu = {1: 1, 2: 2, 3: 42, 4: 24024, 5: 701149020, 6: 1671643033734960}
for k in range(1, 7):
    gk = g_of(k)
    print("g_%d =" % k, gk, "OK" if gk == attendu[k] else "TOMBE attendu %d" % attendu[k])
print("g_7 (computé, hors table reçue) =", g_of(7))

# 2) la fausse identification ASM : A(n) = prod_{j=0}^{n-1} (3j+1)!/(n+j)! (Mills–Robbins–Rumsey, Zeilberger)
def asm(n):
    num = den = 1
    for j in range(n):
        num *= math.factorial(3 * j + 1)
        den *= math.factorial(n + j)
    assert num % den == 0
    return num // den
print("ASM A(1..6) =", [asm(n) for n in range(1, 7)], "— g_3 = 42 contre A(3) = 7 : l'identification ASM tombe dès k = 3")

# 3) l'identité vraie : tableaux de Young standard de forme carrée, formule des équerres (Frame–Robinson–Thrall)
def syt_carre(k):
    hook = 1
    for i in range(k):
        for j in range(k):
            hook *= (i + j + 1)
    f = math.factorial(k * k)
    assert f % hook == 0
    return f // hook
for k in range(1, 8):
    assert syt_carre(k) == g_of(k), k
print("syt_carre == g_k pour k = 1..7 : OK — g_k est le nombre de tableaux de Young standard de forme carrée k x k")

# 4) Narayana : N(n,j) = (1/n) C(n,j) C(n,j-1) ; somme = Catalan ; contre les carrés binomiaux
def narayana(n):
    return [math.comb(n, j) * math.comb(n, j - 1) // n for j in range(1, n + 1)]
def catalan(n):
    return math.comb(2 * n, n) // (n + 1)
print("Narayana(4) =", narayana(4), "somme =", sum(narayana(4)), "= Catalan(4) =", catalan(4))
print("C(3,j)^2    =", [math.comb(3, j) ** 2 for j in range(4)], "somme =", sum(math.comb(3, j) ** 2 for j in range(4)), "= C(6,3) =", math.comb(6, 3))
print("Narayana(5) =", narayana(5), "contre C(4,j)^2 =", [math.comb(4, j) ** 2 for j in range(5)])

# 5) ASM raffinées par position du 1 en première ligne, n = 3 et n = 4, énumération exacte
def lignes_valides(n):
    rows = []
    for row in __import__("itertools").product((-1, 0, 1), repeat=n):
        s, ok = 0, True
        for v in row:
            s += v
            if s not in (0, 1):
                ok = False
                break
        if ok and s == 1:
            rows.append(row)
    return rows
def asm_par_premiere_ligne(n):
    rows = lignes_valides(n)
    counts = [0] * n
    def rec(i, cols, fp):
        if i == n:
            if all(c == 1 for c in cols):
                counts[fp] += 1
            return
        for row in rows:
            nc = list(cols)
            ok = True
            for j, v in enumerate(row):
                nc[j] += v
                if nc[j] not in (0, 1):
                    ok = False
                    break
            if ok:
                nfp = fp if fp is not None else row.index(1)
                rec(i + 1, nc, nfp)
    rec(0, [0] * n, None)
    return counts
c3 = asm_par_premiere_ligne(3)
c4 = asm_par_premiere_ligne(4)
print("ASM n=3 par position du 1 :", c3, "somme", sum(c3), "— contre Narayana(3)", narayana(3))
print("ASM n=4 par position du 1 :", c4, "somme", sum(c4), "— contre Narayana(4)", narayana(4))

# 6) c_k, somme des cubes, t et 2t
def c_of(k):
    return (k * (k - 1) // 2) ** 2
for k in (186, 202, 208, 225, 226, 227, 249, 250, 251):
    s = sum(i ** 3 for i in range(1, k))
    assert s == c_of(k), k
print("c_k = somme des cubes : OK pour k = 186, 202, 208, 225, 226, 227, 249, 250, 251")
print("c_208 =", c_of(208), "c_225 =", c_of(225), "c_226 =", c_of(226), "c_227 =", c_of(227))
print("c_249 =", c_of(249), "c_250 =", c_of(250), "c_251 =", c_of(251))
LN7 = 1e7 * math.log(1e7)
print("10^7 ln(10^7) =", "%.4e" % LN7, "(reçu : 1,6118e8)")
for k in range(2, 7):
    print("t_%d = %.3e" % (k, c_of(k) / LN7))
for k, attendu_2t in ((225, 7.879839079653), (226, 8.021178667736), (227, 8.164411171749), (249, 11.829280538403), (250, 12.020844719859), (251, 12.214726184994)):
    d2t = 2 * c_of(k) / LN7
    print("2t_%d = %.12f  attendu %.12f  %s" % (k, d2t, attendu_2t, "OK" if abs(d2t - attendu_2t) < 5e-10 else "ECART"))

# 7) Q_k : palindromicité, degré, coefficient de x
for k in (208, 226):
    co = [math.comb(k - 1, j) ** 2 for j in range(k)]
    assert co == co[::-1] and len(co) - 1 == k - 1 and co[1] == (k - 1) ** 2
    print("Q_%d : palindrome, degré %d, coefficient de x = %d : OK" % (k, k - 1, co[1]))

# 8) les grands g, seuil depuis les traces publiées
def ln_exact(g):
    s = str(g)
    mant = Decimal(s[:60]) / (Decimal(10) ** 59)
    return (len(s) - 1) * Decimal(10).ln() + mant.ln(), s

for k, digits_att, tete_att, ln_att in ((208, 83639, "20142713614419811132", "192584.3122653587779"),
                                        (225, 99596, "34713133901781954197", "229327.2068697629147"),
                                        (226, 100582, "14101565552382527319", "231596.6549391644076")):
    g = g_of(k)
    lnv, s = ln_exact(g)
    ok_d = len(s) == digits_att
    ok_t = s.startswith(tete_att)
    ok_l = abs(lnv - Decimal(ln_att)) < Decimal("1e-8")
    print("g_%d : %d chiffres (%s), tête %s (%s), ln %s (%s)" % (k, len(s), "OK" if ok_d else "TOMBE", s[:20], "OK" if ok_t else "TOMBE", str(lnv)[:19], "OK" if ok_l else "TOMBE"))

# 9) ln(51076!) et pi(10^7), pi(10^6)
ln51076 = sum(Decimal(i).ln() for i in range(1, 51077))
print("ln(51076!) =", str(ln51076)[:19], "attendu 502648.8307208265760", "OK" if abs(ln51076 - Decimal("502648.8307208265760")) < Decimal("1e-8") else "ECART")

def primes_below(limit):
    sieve = bytearray(b"\x01") * (limit // 2 + 1)
    sieve[0] = 0
    for i in range(1, int(math.isqrt(limit)) // 2 + 1):
        if sieve[i]:
            p = 2 * i + 1
            start = (p * p) // 2
            sieve[start::p] = b"\x00" * len(range(start, len(sieve), p))
    return [2] + [2 * i + 1 for i in range(1, len(sieve)) if sieve[i]]
primes = primes_below(10 ** 7)
print("pi(10^7) =", len(primes), "(attendu 664579)", "pi(10^6) =", len([p for p in primes if p < 10 ** 6]), "(attendu 78498)")

# 10) le piège nommé : les coïncidences petites
print("piège : g_2 = 2 = A(2), g_3 = 42 = A(4) = Catalan(5) ; les suites se touchent petites et divergent dès k = 3")
print("PEIGNE FINI")

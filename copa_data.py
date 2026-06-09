# Grupos e seleções da Copa do Mundo 2026
# Fonte: Sorteio oficial realizado em 5 de dezembro de 2025, Kennedy Center, Washington D.C.

GRUPOS: dict[str, list[str]] = {
    "A": ["🇲🇽 México", "🇿🇦 África do Sul", "🇰🇷 Coreia do Sul", "🇨🇿 República Tcheca"],
    "B": ["🇨🇦 Canadá", "🇧🇦 Bósnia e Herzegovina", "🇶🇦 Catar", "🇨🇭 Suíça"],
    "C": ["🇧🇷 Brasil", "🇲🇦 Marrocos", "🇭🇹 Haiti", "🏴󠁧󠁢󠁳󠁣󠁴󠁿 Escócia"],
    "D": ["🇺🇸 Estados Unidos", "🇵🇾 Paraguai", "🇦🇺 Austrália", "🇹🇷 Turquia"],
    "E": ["🇩🇪 Alemanha", "🇨🇼 Curaçao", "🇨🇮 Costa do Marfim", "🇪🇨 Equador"],
    "F": ["🇳🇱 Holanda", "🇯🇵 Japão", "🇸🇪 Suécia", "🇹🇳 Tunísia"],
    "G": ["🇧🇪 Bélgica", "🇪🇬 Egito", "🇮🇷 Irã", "🇳🇿 Nova Zelândia"],
    "H": ["🇪🇸 Espanha", "🇨🇻 Cabo Verde", "🇸🇦 Arábia Saudita", "🇺🇾 Uruguai"],
    "I": ["🇫🇷 França", "🇸🇳 Senegal", "🇮🇶 Iraque", "🇳🇴 Noruega"],
    "J": ["🇦🇷 Argentina", "🇩🇿 Argélia", "🇦🇹 Áustria", "🇯🇴 Jordânia"],
    "K": ["🇵🇹 Portugal", "🇨🇩 Rep. Dem. do Congo", "🇺🇿 Uzbequistão", "🇨🇴 Colômbia"],
    "L": ["🏴󠁧󠁢󠁥󠁮󠁧󠁿 Inglaterra", "🇭🇷 Croácia", "🇬🇭 Gana", "🇵🇦 Panamá"],
}

# ---------------------------------------------------------------------------
# Bracket oficial da fase eliminatória — Copa do Mundo 2026
# Fonte: FIFA / Wikipedia (2026_FIFA_World_Cup_knockout_stage)
# ---------------------------------------------------------------------------

# Rodada de 32 — (nº_jogo, slot_time1, slot_time2)
# slot: ("1","A") = 1º do Grupo A, ("2","B") = 2º do Grupo B, ("3",None) = melhor 3º
BRACKET_R32: list[tuple] = [
    (73,  ("2", "A"), ("2", "B")),
    (74,  ("1", "E"), ("3", None)),
    (75,  ("1", "F"), ("2", "C")),
    (76,  ("1", "C"), ("2", "F")),
    (77,  ("1", "I"), ("3", None)),
    (78,  ("2", "E"), ("2", "I")),
    (79,  ("1", "A"), ("3", None)),
    (80,  ("1", "L"), ("3", None)),
    (81,  ("1", "D"), ("3", None)),
    (82,  ("1", "G"), ("3", None)),
    (83,  ("2", "K"), ("2", "L")),
    (84,  ("1", "H"), ("2", "J")),
    (85,  ("1", "B"), ("3", None)),
    (86,  ("1", "J"), ("2", "H")),
    (87,  ("1", "K"), ("3", None)),
    (88,  ("2", "D"), ("2", "G")),
]

# Oitavas de final — (nº_jogo, jogo_anterior_1, jogo_anterior_2)
BRACKET_R16: list[tuple] = [
    (89, 73, 75),
    (90, 74, 77),
    (91, 76, 78),
    (92, 79, 80),
    (93, 83, 84),
    (94, 81, 82),
    (95, 86, 88),
    (96, 85, 87),
]

# Quartas de final
BRACKET_QF: list[tuple] = [
    (97,  89, 90),
    (98,  93, 94),
    (99,  91, 92),
    (100, 95, 96),
]

# Semifinais
BRACKET_SF: list[tuple] = [
    (101, 97,  98),
    (102, 99, 100),
]

# Final e disputa pelo 3º lugar derivam das semifinais (gerados no app)

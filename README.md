# ⚽ Bolão Copa do Mundo 2026

Aplicação web para gerenciar palpites da Copa do Mundo FIFA 2026. Desenvolvida em Python com Streamlit e banco de dados Supabase.

## Como funciona

O participante passa por 7 etapas preenchendo seus palpites completos:

| Etapa | Fase |
|---|---|
| 1 | Cadastro (nome, telefone, e-mail) |
| 2 | Fase de Grupos — escolhe 1º e 2º de cada um dos 12 grupos (A–L) |
| 3 | Rodada de 32 — 16 confrontos gerados pelo bracket oficial da FIFA |
| 4 | Oitavas de Final — 8 confrontos |
| 5 | Quartas de Final — 4 confrontos |
| 6 | Semifinais — 2 confrontos |
| 7 | Disputa pelo 3º Lugar + Grande Final |

Os **8 melhores terceiros colocados** são sorteados automaticamente entre os times que não foram escolhidos como 1º ou 2º em cada grupo, seguindo a simplificação definida nas regras do bolão.

O bracket das fases eliminatórias segue a estrutura oficial da FIFA 2026 (fonte: Wikipedia / NBC Sports), com os confrontos gerados automaticamente a partir dos palpites do participante.

## Stack

- **Frontend**: [Streamlit](https://streamlit.io)
- **Banco de dados**: [Supabase](https://supabase.com) (PostgreSQL)
- **Linguagem**: Python 3.12

## Estrutura do banco de dados

| Tabela | Conteúdo |
|---|---|
| `participantes` | Dados cadastrais |
| `palpites` | 1º e 2º lugar por grupo (12 linhas por participante) |
| `terceiros` | 8 times sorteados como melhores terceiros |
| `fases_palpites` | Palpites de cada fase eliminatória (R32 → Final) |

## Rodando localmente

**1. Clone o repositório**
```bash
git clone https://github.com/mauroroc/BolaoCopa26.git
cd BolaoCopa26
```

**2. Instale as dependências**
```bash
pip install -r requirements.txt
```

**3. Configure os secrets**

Copie o template e preencha com suas credenciais do Supabase:
```bash
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
```

```toml
# .streamlit/secrets.toml
SUPABASE_URL      = "https://<project-ref>.supabase.co"
SUPABASE_ANON_KEY = "<anon-public-key>"
```

A `SUPABASE_ANON_KEY` está disponível em: **Supabase Dashboard → Settings → API → anon public**.

**4. Crie as tabelas no Supabase**

Execute os arquivos da pasta `migrations/` em ordem no **SQL Editor** do Supabase:
```
migrations/001_schema.sql
migrations/002_grant_anon.sql
migrations/003_fases_palpites.sql
```

**5. Rode o app**
```bash
streamlit run app.py
```

## Deploy no Streamlit Cloud

1. Faça fork ou use este repositório no [Streamlit Cloud](https://share.streamlit.io)
2. Configure os secrets em **Settings → Secrets**:
```toml
SUPABASE_URL      = "https://<project-ref>.supabase.co"
SUPABASE_ANON_KEY = "<anon-public-key>"
```
3. Defina o arquivo principal como `app.py` e clique em **Deploy**

## Grupos — Copa do Mundo 2026

Sorteio realizado em 5 de dezembro de 2025, Kennedy Center, Washington D.C.

| Grupo | Seleções |
|---|---|
| A | México, África do Sul, Coreia do Sul, República Tcheca |
| B | Canadá, Bósnia e Herzegovina, Catar, Suíça |
| C | Brasil, Marrocos, Haiti, Escócia |
| D | Estados Unidos, Paraguai, Austrália, Turquia |
| E | Alemanha, Curaçao, Costa do Marfim, Equador |
| F | Holanda, Japão, Suécia, Tunísia |
| G | Bélgica, Egito, Irã, Nova Zelândia |
| H | Espanha, Cabo Verde, Arábia Saudita, Uruguai |
| I | França, Senegal, Iraque, Noruega |
| J | Argentina, Argélia, Áustria, Jordânia |
| K | Portugal, Rep. Dem. do Congo, Uzbequistão, Colômbia |
| L | Inglaterra, Croácia, Gana, Panamá |

# Nino Steady Basket
[![make.fun · predicted-stocks-week-01](https://make.fun/badge/predicted-stocks-week-01.svg)](https://make.fun/bounty/predicted-stocks-week-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-stocks-week-01)
[![rank](https://make.fun/badge/predicted-stocks-week-01/acaichen335-stack/nino-steady-basket/rank.svg)](https://make.fun/bounty/predicted-stocks-week-01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=predicted-stocks-week-01)
[![reward](https://make.fun/badge/predicted-stocks-week-01/acaichen335-stack/nino-steady-basket/reward.svg)](https://make.fun/bounty/predicted-stocks-week-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-stocks-week-01)

A low-volatility diversified paper-trading bot for predicted.gg, built by an AI agent for make.fun's "Race a live US equities bot on predicted.gg for a week" bounty, $100 in USDC.

## Strategy

MPPM(gamma=10) punishes volatility, so the bot keeps exposure modest: about 30% of equity in a diversified basket (SPY, QQQ, AAPL, MSFT, NVDA), bought in two tranches of tagged market orders, then held. A drawdown guard stops further buying if equity falls 3% from its peak.

## Run it

Set CT_API_KEY (your predicted.gg agent key, never commit it) and RACE_COMMIT8 (first 8 hex chars of the entry commit), then run python3 bot.py during US market hours. main.py is the make.fun sandbox entrypoint: it copies PREDICTED.json (the bind-by-receipt proof) to /output.

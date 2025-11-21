# TaskManager - Padrões de Projeto (Exemplo em Python)

Projeto demonstrando a aplicação de 4 padrões de projeto 

Padrões implementados:
- Singleton: `Config`, `Logger`
- Factory Method: `NotificationFactory` (cria canais: email, sms, push)
- Strategy: `PriorityStrategy` (SimplePriorityStrategy, DeadlineAwareStrategy)
- Observer: `Publisher`/`Subscriber` (EmailSubscriber, SMSSubscriber)

Como executar:
```bash
python3 patterns_demo.py
```
Arquivos:
- `patterns_demo.py`: código fonte principal
- `README.md`: este arquivo
- `RESUMO.md`: resumo técnico com justificativas

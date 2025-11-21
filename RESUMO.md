# RESUMO - Estudo e Justificativas


Padrões escolhidos e justificativas:

1. Singleton
- Por que foi escolhido: Garantir uma única instância de configuração/Logger na aplicação.
- Problema que resolve: Evita múltiplas instâncias conflitantes e facilita acesso a configurações globais.
- Benefícios: Consistência, facilidade de acesso.
- Código sem o padrão: Teríamos objetos `Config`/`Logger` espalhados, dificultando manutenção.

2. Factory Method
- Por que: Abstrair criação de diferentes canais de notificação (Email, SMS, Push).
- Problema: Evita espalhar condicionais `if channel == ...` pelo código consumidor.
- Benefícios: Extensibilidade para novos canais sem alterar consumidores.

3. Strategy
- Por que: Para permitir diferentes formas de calcular prioridade de tarefas.
- Problema: Lógica de prioridade acoplada tornaria difícil trocar critérios.
- Benefícios: Trocar política em tempo de execução, testabilidade.

4. Observer
- Por que: Notificar interessados (subscribers) quando eventos (e.g. nova task) acontecem.
- Problema: Código acoplado entre gerenciador de tarefas e mecanismos de notificação.
- Benefícios: Desacoplamento entre emissor e ouvintes, fácil adição/remoção de listeners.


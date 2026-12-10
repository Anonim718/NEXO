# Plano GEN 01 — 2026-12-10
O braço ESP32/PCA9685/MG996R é o objetivo atual; o robô móvel Arduino anterior é legado preservado. A nova simulação Python não comunica com hardware. Os ângulos e o limiar de distância são fictícios. Começa bloqueada, exige uma leitura virtual válida e reativação manual. Dados inválidos bloqueiam o sistema; recuperar a leitura não reativa movimentos automaticamente.

## Próximos passos
1. Importar os ficheiros locais v07 após disponibilização pelo utilizador, sem credenciais ou modelos binários; preservar o original.
2. Isolar dependências do reconhecimento de voz e reproduzir o conflito OpenMP sem atalhos que desativem verificações de segurança.
3. Reconciliar a interface Python com o firmware C++ virtual dos builds semanais; validar protocolo e testes.
4. Sensores e indicadores simulados; voz, visão e IA com interfaces independentes.
5. Avaliar Raspberry Pi em bancada, medir latência e consumo; só posteriormente planear ligação física com professor/técnico.

Não há confirmação de compilação ESP32, nem de integração real dos motores, câmaras ou sensores. Não ativar hardware a partir desta camada.

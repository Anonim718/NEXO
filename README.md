# N.E.X.O. | GEN 01

Núcleo Eletrónico de eXecução e Operações. Assistente robótico educativo de braço articulado, voz, visão e IA híbrida.

## Estado (2026-12-10)
- A arquitetura histórica de robô móvel Arduino está preservada em `software/` e documentada em [README histórico](docs/legacy-mobile-readme.md). Não é o firmware do braço ESP32.
- A nova integração de braço é exclusivamente virtual, em `nexo_arm/`. Não contém GPIO, PWM, I2C, drivers físicos ou ligação a dispositivos.
- Os builds 001/002 do chat e o protótipo local de IA v07 ainda não estão importados integralmente. Qwen/Piper foram testados localmente segundo o utilizador; Whisper v07 tem conflito OpenMP.
- Hardware físico, Android, sensores reais, voz e visão integradas continuam pendentes.

## Executar sem hardware
Python 3.10+:
```bash
python -m nexo_arm
python -m pytest software/test_arm_sim.py
```
O primeiro comando aceita um objeto JSON por linha; exemplos: `{"action":"status"}`, `{"action":"distance","cm":100}`, `{"action":"reset"}`, `{"action":"move","axis":0,"angle":45}`, `{"action":"stop"}`. A simulação começa bloqueada e não tem acesso a dispositivos físicos.

## Organização
- `nexo_arm/`: integração virtual atual
- `software/test_arm_sim.py`: testes da nova integração
- `software/`, `ai/`, `voice/`: arquitetura histórica e componentes reutilizáveis; não confundir com a integração atual
- [Plano de integração](docs/gen01-integration.md)
- [Opções Raspberry Pi](docs/compute-options.md)

Nenhum movimento físico deve ser ativado sem validação técnica e supervisão. Os limites simulados não são calibração.

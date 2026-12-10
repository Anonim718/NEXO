# Opções de processamento
- A: um Raspberry Pi 5 (8 ou 16 GB) para voz, IA pequena, visão e interface; ESP32 existente para controlo dedicado futuro. Melhor ponto de partida.
- B: dois Pi 5, um para voz/IA e outro para visão/serviços; dois ESP32 para funções separadas, se necessário. Mais custo, calor, energia e complexidade. RAM não se soma automaticamente para um modelo.
- C: Pi 5 e acelerador AI HAT+ para visão compatível; AI HAT+ 2 acrescenta suporte a modelos generativos compatíveis. Confirmar modelos suportados antes da compra.
- D: telemóvel para IA e ESP32, alternativa de menor custo, mas dependente de compatibilidade e integração Android.

Reutilizar Qwen 2.5 3B/Piper/Whisper apenas após verificar compatibilidade ARM64 e desempenho. Não pressupor conversação instantânea nem autonomia de bateria. Usar fontes comerciais adequadas e supervisão técnica. Câmara USB ou Camera Module compatível simplifica a visão; câmaras existentes não validadas.

Referências: https://www.raspberrypi.com/products/raspberry-pi-5/ ; https://www.raspberrypi.com/documentation/computers/ai.html

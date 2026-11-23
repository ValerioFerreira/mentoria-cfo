# Matéria-prima da costura de informatica/autenticacao

Trechos dos capítulos de origem que não couberam numa seção só. Use o que servir na abertura, nos objetivos, no Mapa da seção e no Para fixar; o resto pode ser descartado.

### Abertura e objetivos de informatica/a02/s04

A consolidação de perímetros lógicos seguros nas corporações policiais e de bombeiros exige a escolha judiciosa de cifras robustas e mecanismos intransponíveis de identificação de usuários. O controle de acesso a bancos de dados de mandados de prisão, boletins de ocorrência e despachos operacionais depende da validação inequívoca de identidade. Este capítulo analisa os principais algoritmos simétricos e assimétricos consolidados na indústria, examina a taxonomia dos fatores de autenticação e detalha a arquitetura de autenticação forte e multifator (MFA).

> [!objetivos]
> - Comparar a robustez, tamanho de chaves e aplicabilidade dos principais algoritmos simétricos e assimétricos.
> - Compreender a autenticidade e dominar a tríade de fatores de autenticação: conhecimento intelectual memorizado, posse material do dispositivo e inerência biométrica corporal.
> - Analisar a anatomia dos ataques de força bruta contra senhas e as práticas recomendadas de higiene de credenciais.
> - Explorar os mecanismos de posse: smartcards, tokens físicos e protocolos de senhas descartáveis (TOTP e HOTP).
> - Diferenciar autenticação em dois fatores (2FA), autenticação multifator (MFA) e autenticação forte.

### Mapa e Para fixar de informatica/a02/s04

## Mapa do capítulo

```mermaid Síntese dos métodos de autenticação e cifras
flowchart TD
    AUTENTIC[Controle de Acesso e Cifras] --> ALGOR[Principais Algoritmos]
    AUTENTIC --> FATORES[Fatores de Autenticação]
    AUTENTIC --> FORTE[Autenticação Forte / MFA]
    
    ALGOR --> AES[AES: Simétrico Moderno de 128/192/256 bits]
    ALGOR --> RSA[RSA: Assimétrico Fatoração 2048+ bits]
    ALGOR --> DH[Diffie-Hellman: Troca de Chaves]
    
    FATORES --> SABE[O que você SABE: Senha, PIN, Pergunta]
    FATORES --> TEM[O que você TEM: Smartcard, Token, TOTP/HOTP]
    FATORES --> EH[O que você É: Biometria Digital, Face, Íris]
    
    FORTE --> F1[2FA: Exatamente dois fatores distintos]
    FORTE --> F2[MFA: Dois ou mais fatores combinados]
    FORTE --> F3[Forte: Requer categorias taxonômicas diferentes]
```

### Para fixar

- O DES é simétrico obsoleto com chave efetiva de 56 bits; o 3DES aplica três rodadas mas é lento; e o RC4 foi banido devido a falhas estatísticas no fluxo.
- O AES é o padrão global simétrico desde 2001, operando com blocos de 128 bits e chaves de 128, 192 e 256 bits sem falhas conhecidas.
- O RSA é o algoritmo assimétrico dominante para assinaturas e chaves de 2048 a 4096 bits; o ECC alcança a mesma proteção com chaves menores de 256 bits.
- O protocolo Diffie-Hellman atua exclusivamente no intercâmbio de chaves sobre canal inseguro, não realizando encriptação de mensagens nem assinaturas.
- A autenticação apoia-se em três fatores: conhecimento mental, posse de artefato e características biológicas inerentes.
- Senhas são vulneráveis a ataques de dicionário e força bruta; a proteção exige frases longas, caracteres mistos e bloqueio de tentativas.
- O fator de posse abrange smartcards com chip criptográfico, chaves físicas USB (FIDO2) e aplicativos geradores de senhas de uso único (OTP).
- O algoritmo TOTP gera códigos baseados no tempo expirando a cada 30 segundos, enquanto o HOTP avança mediante contador incremental.
- A autenticação multifator (MFA) exige dois ou mais fatores; e a autenticação forte exige expressamente fatores de categorias taxonômicas distintas.

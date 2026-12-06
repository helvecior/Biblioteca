# Skyrim SE PS4: CUSA05333 (US) → CUSA05486 (EU)

Pesquisa feita em 06/12/2026.

## Regiões e versões

| | CUSA05333 | CUSA05486 |
|---|---|---|
| Região | EUA (UP1003) | Europa (EP1003) |
| Patches | 01.04 … 01.17, 01.20 … 01.32 | 01.01 … 01.17, 01.20 … 01.32 |
| 01.17 | 4,5 GB, FW 7.00, criado em 12/11/2019 | 4,5 GB, FW 7.00, criado em 12/11/2019 |
| Mais recente | 01.32 (24/08/2026) | 01.32 (24/08/2026) |

Fonte: orbispatches.com/CUSA05333 e orbispatches.com/CUSA05486. Do 01.09 em diante as duas regiões
saem no mesmo dia, com o mesmo tamanho e o mesmo firmware.

## O que existe para CUSA05333 no PS4 Cheats Manager

O PS4 Cheats Manager puxa de dois repositórios oficiais:
- GoldHEN_Cheat_Repository (cheats .json/.shn/.mc4): **não tem nada para CUSA05333.**
- illusion0001/PS4-PS5-Game-Patch (patches .xml): arquivo `Skyrim-Orbis.xml`, só com a ID CUSA05333, versão 01.17:

| Patch | Autor | Endereço | Valor (bytes32) |
|---|---|---|---|
| 60 FPS Unlock | illusion | 0x013a3a55 | 0x00000001 |
| Resolution Patch (720p for Base) | illusion | 0x016695ab / 0x016695af | 1280 / 720 |

O formato de patch não traz os bytes originais, só o valor novo.

## O que já existe para CUSA05486 (a sua versão)

O repositório de cheats tem mais coisas para a versão EU do que para a US:
- 01.00 (.json, .shn, .mc4): vida/stamina/magia infinitas, dinheiro infinito, duplicar dinheiro, comprar para ganhar dinheiro.
- 01.09 (.shn, .mc4, por TLH): vida/magia/stamina e outros.
- 01.17 (.json, por Wander): moedas no máximo, 99 itens de craft, 99 pontos de perk, skills e atributos no máximo.

## Avaliação do port

A Bethesda gera o mesmo executável para todas as regiões. Prova disso no mesmo repositório: o
`Fallout4-Orbis.xml` (mesma engine) usa um único endereço para CUSA02557 (US), CUSA02962 (EU) e
CUSA03450 na mesma versão. Somando os dados do 01.17 idênticos nas duas regiões, o mais provável é
que os patches funcionem em CUSA05486 01.17 **sem mudar nenhum endereço**. Basta trocar a TitleID.

Arquivo pronto: `CUSA05486.xml`. Vai em `/data/GoldHEN/patches/xml/CUSA05486.xml` no PS4. O pacote
oficial usa um arquivo por TitleID, gerado pelo `.ci/file-autogen-xml.py`.

Atenção: os dois patches só valem para a versão 01.17. Nas versões 01.20 a 01.32 o eboot muda e os
endereços deixam de valer.

## Pendências
1. Qual versão (patch) do Skyrim está instalada no seu PS4.
2. Se não for a 01.17: o eboot.bin descriptografado da sua versão e, se possível, o da 01.17, para
   localizar os mesmos pontos por busca de padrão.
3. Se for a 01.17 e o patch não funcionar: o eboot.bin descriptografado, para conferir os bytes nos
   dois endereços.

## Port para a 1.30 (06/12/2026)

Eboots recebidos descriptografados (ELF, base 0; offset no arquivo = endereço + 0x4000).
Cheats usam o endereço direto; patches GoldHEN usam endereço + 0x400000.

### Patches (`CUSA05486.xml`, entradas AppVer 01.30)
- 60 FPS: valor padrão de `iVSyncPresentInterval:Display` 2 → 1, nos dois inicializadores (0x01433ec1, 0x01433f20).
- 720p: `movabs rax, 1920|1080<<32` → 1280/720 (0x016f4b80, 0x016f4b84). O mesmo código existe na 01.00.

### Cheats (`CUSA05486_01.30.json`)
| Cheat | Endereço 1.30 | Como foi encontrado | Confiança |
|---|---|---|---|
| Vida/Stamina/Magia infinitas | 846205 | Função idêntica à 01.00 (7988D5) | Alta |
| Itens/dinheiro não diminuem | 13F192 | Mesma função de remover item da 01.00 (13CFBF), recompilada | Média |
| Duplicar itens/dinheiro | 13F192 | Mesmo ponto | Média |
| Moedas no máximo (pegar pilha) | 139D35 | Código idêntico após o ponto da 01.00 (139D49) | Alta |
| 99 itens de craft | 13F192 + cave 2216800 | Mesmo ponto da remoção | Média |
| 99 pontos de perk | AEB4C3 | Campo de perks mudou de 0xA11 (01.00) / 0xA31 (01.17) para 0xA39; função do menu de skills | Alta |
| Skills e atributos no máximo | 7DAEAC + cave 2216840 | Função idêntica à 01.00 (729F94) | Alta |

Os caves ficam no fim do segmento de código, uma área zerada e sem uso.
"Itens não diminuem", "Duplicar" e "99 itens de craft" mexem no mesmo ponto: ative só um de cada vez.
"Buy To Earn Money" (01.00) ficou de fora porque os bytes dele já não batem nem na própria 01.00.

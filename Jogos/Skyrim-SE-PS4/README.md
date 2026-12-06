# Skyrim Special Edition (PS4): port de mods para CUSA05486 1.30

> **Status dos testes (06/12/2026, CUSA05486 1.30):**
> - ✅ **60 FPS**: funcionando (confirmado pelo contador de FPS).
> - ✅ **720p**: funcionando.
> - ⏳ **Cheats**: ainda não testados. Use por sua conta e faça backup do save antes.

## O que é

Os mods do Skyrim publicados no PS4 Cheats Manager existem para a versão americana (**CUSA05333**)
ou para versões antigas da europeia. Eu tenho a versão europeia (**CUSA05486**) atualizada para a
**1.30**, para a qual não havia nenhum patch nem cheat. Esta pasta reúne o port desses mods.

| | CUSA05333 | CUSA05486 |
|---|---|---|
| Região | EUA (UP1003) | Europa (EP1003) |
| Mods existentes | Patches de 60 FPS e 720p (01.17) | Cheats 01.00, 01.09 e 01.17 |
| Port feito aqui | | Patches e cheats para a **01.30** |

### Por que não bastou trocar a TitleID

A Bethesda gera o mesmo executável para todas as regiões, então na mesma versão os endereços são
iguais. Mas a 1.30 foi recompilada: os endereços e os padrões de bytes da 01.17 não batem mais.
Cada patch e cheat foi localizado de novo no `eboot.bin` descriptografado da 1.30, comparando com o
da 01.00. Os detalhes estão no [RELATORIO.md](./RELATORIO.md).

## Arquivos

| Pasta | Arquivo | O que é |
|---|---|---|
| [patches/](./patches/) | `CUSA05486.xml` | Patches GoldHEN: 60 FPS e 720p para a 01.30 (e os originais da 01.17) |
| [cheats/](./cheats/) | `CUSA05486_01.30.json` | 7 cheats portados para a 01.30 |
| [referencias/CUSA05333-original/](./referencias/CUSA05333-original/) | `Skyrim-Orbis_CUSA05333.xml` | Patch original da versão americana, usado como base |
| [referencias/CUSA05486-comunidade/](./referencias/CUSA05486-comunidade/) | `.json`, `.shn`, `.mc4` | Cheats da comunidade para a 01.00, 01.09 e 01.17 |
| | [RELATORIO.md](./RELATORIO.md) | Relatório técnico do port |

### Cheats da 1.30 (ainda não testados)

- Vida/Stamina/Magia infinitas
- Itens/dinheiro não diminuem
- Duplicar itens/dinheiro ao usar
- Moedas no máximo (ao pegar uma pilha de um corpo)
- 99 itens de craft (depois de gastar)
- 99 pontos de perk (ao subir de nível)
- Skills e atributos no máximo (precisa salvar e carregar o jogo depois de ativar)

"Itens não diminuem", "Duplicar" e "99 itens de craft" mexem no mesmo ponto do código: ative só um
de cada vez.

## Como instalar no PS4 (GoldHEN)

1. Envie os arquivos por FTP (GoldHEN, porta 2121):
   - `patches/CUSA05486.xml` para `/data/GoldHEN/patches/xml/`
   - `cheats/CUSA05486_01.30.json` para `/data/GoldHEN/cheats/json/`
2. Abra o jogo e ative os patches e cheats pelo menu do GoldHEN.

## O que não está aqui

Os executáveis do jogo (`eboot.bin` das versões 01.00 e 01.30), usados para fazer o port, **não**
estão no repositório. Eles têm direitos autorais da Bethesda, e este repositório é público. Os
patches e cheats só guardam endereços e alguns bytes, então podem ser publicados.

## Créditos

- Patches originais de 60 FPS e 720p: **illusion**, em
  [illusion0001/PS4-PS5-Game-Patch](https://github.com/illusion0001/PS4-PS5-Game-Patch).
- Cheats originais da CUSA05486: **Mrpc85**, **TLH** e **Wander**, em
  [GoldHEN/GoldHEN_Cheat_Repository](https://github.com/GoldHEN/GoldHEN_Cheat_Repository).
- Port para a 1.30: Helvecio, com a ajuda do Claude.

---

[Voltar para Jogos](../README.md)

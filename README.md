# Pets for Codex

Pets animados personalizados para o Codex. Este repositório começa com o pet **Neymar**, um mascote de futebol inspirado em elementos visuais brasileiros e preparado para o formato de sprites v2 do Codex.

> Projeto independente e não oficial. Não é afiliado, patrocinado ou endossado por Neymar, seus representantes, clubes, federações ou marcas mencionadas por associação temática.

## Neymar

### Pré-visualizações

![Neymar animated preview](docs/neymar-demo.gif)

![Neymar em idle](docs/screenshots/neymar-idle.png)
![Neymar de frente](docs/screenshots/neymar-front.png)
![Neymar correndo](docs/screenshots/neymar-running.png)

| Campo | Valor |
|---|---|
| ID | `neymar` |
| Versão do sprite | `2` |
| Formato | WebP |
| Atlas | 8 colunas × 11 linhas |
| Célula | 192 × 208 px |
| Tamanho total | 1536 × 2288 px |

Arquivos do pet:

- [`neymar/pet.json`](neymar/pet.json) — manifesto do pet.
- [`neymar/spritesheet.webp`](neymar/spritesheet.webp) — atlas de animações.

## Instalação local

O diretório `neymar/` pode ser copiado para a pasta de pets personalizados do Codex:

```text
<CODEX_HOME>/pets/neymar/
```

O manifesto e o spritesheet devem permanecer juntos, com os nomes originais.

## Regras do projeto

1. Um pet por diretório, sempre com `pet.json` e `spritesheet.webp`.
2. O manifesto deve declarar `spriteVersionNumber: 2` e apontar para o arquivo real do atlas.
3. O atlas final deve medir 1536×2288 px, com células de 192×208 px.
4. Não incluir logos, textos, marcas registradas ou material de terceiros sem autorização.
5. Pets inspirados em pessoas reais devem ser descritos como interpretações não oficiais e não podem sugerir endosso.
6. Alterações visuais devem preservar transparência, identidade, legibilidade em tamanho pequeno e as 9 animações padrão mais as 16 direções de olhar.
7. Arquivos gerados, previews temporários e credenciais nunca devem ser commitados.
8. Toda contribuição deve passar pela checklist de validação e por revisão antes do merge.

## Licença

O código e a documentação são distribuídos sob a licença MIT. O artwork dos pets, incluindo spritesheets e referências, é distribuído sob Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0), salvo indicação contrária no diretório do pet.

Consulte [`LICENSE`](LICENSE), [`LICENSE-ARTWORK`](LICENSE-ARTWORK) e [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Release atual

### v0.1.0 — Neymar

- Primeiro pet publicado no projeto.
- Atlas v2 completo para uso no Codex.
- Manifesto, spritesheet e prévias incluídos.

## Status

| Pet | Status |
|---|---|
| Neymar | Disponível — v2 |

Novos pets serão adicionados em diretórios próprios, sem alterar os arquivos de outro pet sem motivo explícito.

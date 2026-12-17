# M_Service

<!-- M-UPSTREAM-DOCS:BEGIN -->
## M_Service — adaptação do projeto original

**Origem:** [cauliflowermossgrape/idrive7-apps](https://github.com/cauliflowermossgrape/idrive7-apps) · [base aceite 24afb6465027](https://github.com/cauliflowermossgrape/idrive7-apps/commit/24afb6465027f4b4cb342251ae7ae306c8643086)

**Alterações específicas da nossa aplicação:** Nome e ícone próprios. Margem transparente para o foco nativo; layout, lógica e funções originais preservados.

**Instalação da versão M:** [M_STORE](https://github.com/nunovelasco-creator/M_STORE#estado-atual--current-status). Não instalar simultaneamente a versão original com o mesmo ID.

### Descrição e imagens do autor original

> As imagens e instruções originais documentam o upstream; não são garantia de que o layout M ou a validação física sejam idênticos.

- **Service** — The car's service requirements (BMW Condition Based Service) as the iDrive's own *Vehicle status > Service requirements* shows them: engine oil, brakes, brake fluid, vehicle check, inspection and the rest, each with the distance and date the car gives (in its own language and units; a language the app's fonts have no glyphs for, such as Korean, shows the item's English name and the date's numbers instead of a "?" per character), coloured green / yellow / red, a summary of the next service, and the item's service hint text as details. Read from the instrument cluster (`KombiInterface_2`). Read-only: these cars offer the head unit no service reset (that is done in the cluster's own menu or by a workshop).

![Original service screenshot](https://raw.githubusercontent.com/cauliflowermossgrape/idrive7-apps/24afb6465027f4b4cb342251ae7ae306c8643086/docs/screens/service.png)

[Documentação e instruções originais completas](docs/upstream/README.md) · [Licença original](docs/upstream/LICENSE.original)

<!-- M-UPSTREAM-DOCS:END -->

<!-- M-DOCS:BEGIN -->
## Estado atual / Current status

> Secção gerada automaticamente a partir do código, releases e catálogo. Não implica validação física no MGU. As secções descritivas abaixo mantêm o histórico do projeto.

- **Última alteração na main:** [f70cf1df](https://github.com/nunovelasco-creator/M_Service/commit/f70cf1dfa2f9d6e98bdbcf2e55e1a5b3b8ab60e1) — 2026-12-17
- **Código e histórico:** [Commits](https://github.com/nunovelasco-creator/M_Service/commits/main) · [Releases](https://github.com/nunovelasco-creator/M_Service/releases) · [Testes / Actions](https://github.com/nunovelasco-creator/M_Service/actions)
- **Base upstream registada:** [24afb646](https://github.com/cauliflowermossgrape/idrive7-apps/commit/24afb6465027f4b4cb342251ae7ae306c8643086)

### Versões no código / Source versions

| Componente | Versão | Fonte |
|---|---|---|
| M&#95;Service | 1.7.11 | [Manifesto](https://github.com/nunovelasco-creator/M_Service/blob/main/apps/service/app.json) |

### Publicações recentes / Recent releases

- [v1.7.10](https://github.com/nunovelasco-creator/M_Service/releases/tag/v1.7.10) — 2026-12-17
- [Catálogo de instalação](https://github.com/nunovelasco-creator/M_Service/releases/tag/catalog)
- [Consultar versões efetivamente disponíveis na M_STORE](https://github.com/nunovelasco-creator/M_STORE#estado-atual--current-status)

### Histórico recente / Recent changes

- [f70cf1df](https://github.com/nunovelasco-creator/M_Service/commit/f70cf1dfa2f9d6e98bdbcf2e55e1a5b3b8ab60e1) · 2026-12-17 — Align M&#95;Service 1.7.11 manifest with existing M&#95;STORE renderer 2.1.19
- [de36edb4](https://github.com/nunovelasco-creator/M_Service/commit/de36edb4bbf527acf81a3bdb7940cfcccc29952c) · 2026-12-17 — docs: mirror original application documentation
- [c38670d1](https://github.com/nunovelasco-creator/M_Service/commit/c38670d15630bbc588b9b6c1db54c3165afdb52a) · 2026-12-17 — Configure guarded 12-hour upstream qualification, SDK-free packaging, documentation and publishing
- [71059439](https://github.com/nunovelasco-creator/M_Service/commit/71059439ebef61ee36a4ff21cee5cb322579a3ee) · 2026-12-17 — Import exact upstream Service 1.7.9 source with approved M&#95;Service icon and branding
- [48a41aac](https://github.com/nunovelasco-creator/M_Service/commit/48a41aac8657e2c7edad2eccfdc232ac0aed9e0c) · 2026-12-17 — Initial commit

<!-- M-DOCS:END -->

Adaptação independente da [Service](https://github.com/cauliflowermossgrape/idrive7-apps/tree/24afb6465027f4b4cb342251ae7ae306c8643086/apps/service) para BMW MGU. Código funcional, layout, menus, configurações e ID original `service` preservados. Alterações locais: nome, ícone próprio de 140 × 140 com margem transparente para o foco nativo, versão de distribuição 1.7.11. Não instalar em simultâneo com a versão original. Primeira distribuição ID7; validação física pendente.

![M_Service](apps/service/icon.png)

Base upstream 1.7.9 / [24afb6465027](https://github.com/cauliflowermossgrape/idrive7-apps/commit/24afb6465027f4b4cb342251ae7ae306c8643086). Licença MIT e créditos originais preservados. [M_STORE](https://github.com/nunovelasco-creator/M_STORE) · [Política upstream](https://github.com/nunovelasco-creator/M_STORE/blob/main/UPSTREAM_POLICY.md) · [Manual original](https://github.com/cauliflowermossgrape/idrive7-apps/blob/24afb6465027f4b4cb342251ae7ae306c8643086/README.md)

### Compatibilidade da M_STORE

A versão 1.7.11 apenas alinha o requisito mínimo do manifesto com `idrive7-renderd 2.1.19`, já distribuído pela M_STORE. O upstream Service 1.7.9 requer 2.1.15. Nenhum runtime é incluído, substituído ou alterado; a qualificação física continua pendente. Os 12 ficheiros JavaScript originais mantêm os hashes upstream.

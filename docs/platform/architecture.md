# 🏗️ Arquitetura da Plataforma

Nossa plataforma de CI/CD foi construída seguindo o padrão de **Monolito Modular**, permitindo escalabilidade organizacional sem sacrificar governança, reuso ou Developer Experience.

A arquitetura foi desenhada para suportar dezenas — ou centenas — de squads consumindo capacidades compartilhadas de engenharia de forma segura e desacoplada.

---

# 🎯 Objetivos Arquiteturais

A arquitetura da plataforma busca resolver alguns problemas clássicos de CI/CD corporativo:

- Duplicação de pipelines entre squads
- Crescimento descontrolado de YAML
- Ausência de governança central
- Alto acoplamento com vendors
- Falta de reutilização
- Alto custo operacional de manutenção
- Blast radius elevado em mudanças de pipeline

---

# 🧠 Por que Monolito Modular?

Em vez de múltiplos repositórios desacoplados e difíceis de governar, centralizamos a engenharia da plataforma em um único domínio organizacional.

Isso nos permite:

- Compartilhar capacidades entre squads
- Aplicar segurança centralizada
- Reutilizar componentes
- Padronizar comportamentos
- Evoluir a plataforma de forma previsível

!!! info "Importante"
    Apesar de ser um monolito, os módulos possuem fronteiras explícitas e independência lógica clara.

---

# 📦 Estrutura Arquitetural

A plataforma é organizada em três camadas principais.

```text
/core
/modules
/squads
```

---

# 1️⃣ Core Domain (`/core`)

O `core` representa o domínio fundamental da plataforma.

Nenhum módulo de negócio deve introduzir dependências circulares sobre esta camada.

---

## 🎯 Responsabilidades do Core

O Core centraliza capacidades compartilhadas entre todos os módulos corporativos.

Exemplos:

- Cache global corporativo
- Gestão de segredos
- Helpers de containers
- Volumes padronizados
- Convenções organizacionais
- Logging
- Observabilidade
- Policies internas

---

## ⚡ Exemplo — Cache Corporativo

```python
from dagger import dag


def global_cache(name: str):
    return dag.cache_volume(f"global-{name}")
```

Esse padrão garante:

- Reuso entre pipelines
- Builds mais rápidas
- Menor consumo computacional
- Consistência operacional

---

## 🔒 Benefícios Arquiteturais

!!! success "Vantagens"
    - Zero duplicação de utilitários
    - Centralização de governança
    - Reuso organizacional
    - Menor custo operacional

---

# 2️⃣ Bounded Contexts (`/modules`)

Os módulos representam os **Bounded Contexts** da plataforma.

Cada módulo encapsula capacidades específicas de um ecossistema tecnológico.

Exemplos:

```text
/modules/dotnet
/modules/node
/modules/python
/modules/security
/modules/docker
```

---

# 🎯 Objetivo dos Módulos

Os módulos abstraem toda a complexidade operacional das squads.

As squads não precisam conhecer:

- Imagens base
- Estratégias de cache
- Configuração de SDK
- Hardening
- Segurança
- Otimizações de build
- Regras corporativas

Tudo isso é encapsulado na plataforma.

---

# 🧩 Exemplo — Módulo .NET

O módulo `.NET` encapsula:

- SDK Microsoft
- Restore
- Build
- Test
- Publish
- Cache NuGet
- Segurança
- Convenções organizacionais

---

## Fluxo interno

```python
return (
    dag.container()
    .from_("mcr.microsoft.com/dotnet/sdk:8.0")
    .with_mounted_cache(
        "/root/.nuget/packages",
        core.global_cache("nuget"),
    )
)
```

!!! info "Abstração"
    A squad não precisa implementar cache, restore ou configuração do SDK manualmente.

---

# 3️⃣ Application Layer (`/squads`)

A camada de aplicação representa o consumo da plataforma pelas squads.

Aqui existe apenas:

- Orquestração
- Fluxo de negócio
- Sequenciamento declarativo

---

# 🎯 Responsabilidade das Squads

As squads apenas consomem capacidades da plataforma.

Exemplo:

```python
from dagger import dag


return (
    dag.dotnet()
    .test(source)
    .build_api(source)
)
```

---

# 📦 Instalação de Dependências

Os módulos corporativos são consumidos diretamente via Git:

```bash
dagger install github.com/company/platform/modules/dotnet@v1.2.0
```

Isso transforma a plataforma em um ecossistema GitOps totalmente versionado.

---

# 🔄 Fluxo de Dependência

A relação entre os componentes segue uma hierarquia clara.

```mermaid
graph TD

    Squad["Squad Pipeline"]
    Dotnet["Dotnet Module"]
    Core["Core Module"]

    Squad --> Dotnet
    Dotnet --> Core
```

---

# 🛡️ Blast Radius Controlado

Um dos principais desafios em plataformas compartilhadas é evitar que mudanças centrais quebrem pipelines de produção inesperadamente.

Nossa estratégia utiliza:

- Versionamento semântico
- Git tags
- Dependências explícitas
- GitOps

---

# 🔖 Versionamento via Git Tags

As squads nunca dependem diretamente da branch `main`.

Em vez disso:

```bash
dagger install github.com/company/platform/modules/dotnet@v1.2.0
```

Isso garante:

- Reprodutibilidade
- Segurança operacional
- Controle de rollout
- Atualizações previsíveis

---

# 🚨 Cenário de Breaking Change

Quando um módulo corporativo recebe mudanças incompatíveis:

```text
v1.2.0 → v2.0.0
```

As squads:

✅ NÃO quebram automaticamente  
✅ NÃO sofrem impacto imediato  
✅ NÃO recebem alterações não validadas

---

## Fluxo Seguro de Atualização

```mermaid
sequenceDiagram

    participant Platform Team
    participant Git Repository
    participant Squad

    Platform Team->>Git Repository: Release v2.0.0
    Squad->>Git Repository: Continua usando v1.2.0
    Squad->>Squad: Planeja migração
    Squad->>Git Repository: Atualiza para v2.0.0
```

---

# 🚀 GitOps como Pilar

Toda a plataforma é controlada por Git.

Isso inclui:

- Dependências
- Versionamento
- Releases
- Evolução da engine
- Governança
- Auditoria

---

# 🧠 Benefícios Estratégicos

| Capacidade | Resultado |
|---|---|
| Reutilização | Menos toil operacional |
| Modularidade | Evolução previsível |
| GitOps | Controle total de mudanças |
| Versionamento | Blast radius reduzido |
| Encapsulamento | Squads mais produtivas |
| Governança | Segurança centralizada |

---

# 📚 Conclusão

O modelo de Monolito Modular nos permite construir uma plataforma corporativa altamente reutilizável sem sacrificar:

- Escalabilidade
- Governança
- Segurança
- Developer Experience
- Independência tecnológica


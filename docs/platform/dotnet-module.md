# ⚙️ Módulo Corporativo `.NET`

O módulo `.NET` encapsula toda a complexidade operacional necessária para compilação, testes e publicação de aplicações .NET dentro da plataforma corporativa.

O objetivo é transformar pipelines em uma experiência:

- Reutilizável
- Padronizada
- Segura
- Reproduzível
- Governável

---

# 🎯 Objetivo do Módulo

Sem a plataforma, cada squad precisaria implementar manualmente:

- Imagem SDK do .NET
- Restore de dependências
- Estratégia de cache
- Execução de testes
- Publicação de artefatos
- Segurança
- Hardening
- Convenções organizacionais

Isso gera:

!!! warning "Problema Organizacional"
    Duplicação massiva de código de pipeline, inconsistência operacional e alto custo de manutenção.

O módulo `.NET` resolve isso centralizando toda a engenharia em um único domínio reutilizável.

---

# 🧠 Capacidades do Módulo

O módulo fornece capacidades prontas para consumo pelas squads.

| Capability | Descrição |
|---|---|
| `restore()` | Restaura dependências NuGet |
| `build()` | Compila a aplicação |
| `test()` | Executa testes automatizados |
| `build_api()` | Publica aplicações ASP.NET |
| `publish()` | Gera artefatos finais |
| `with_cache()` | Injeta cache corporativo |
| `with_sdk()` | Injeta SDK padronizado |
| `security_scan()` | Executa validações de segurança |

---

# 🏗️ Arquitetura Interna

O módulo é estruturado como um **Bounded Context** especializado em workloads .NET.

```text
/modules/dotnet
├── src/dotnet
│   ├── main.py
│   ├── sdk.py
│   ├── build.py
│   ├── tests.py
│   └── publish.py
```

---

# 🔗 Dependência do Core

O módulo importa capacidades compartilhadas do `core`.

Exemplo:

- Cache global
- Logging
- Policies
- Segredos
- Helpers de container

---

# ⚡ Cache Corporativo

O cache NuGet é padronizado através do Core Domain.

```python
from core.cache import global_cache


nuget_cache = global_cache("nuget")
```

---

# 🚀 Encapsulamento do SDK Microsoft

O módulo encapsula toda a configuração do SDK da Microsoft.

---

## Exemplo Simplificado

```python
from dagger import dag


def sdk_container():

    return (
        dag.container()
        .from_("mcr.microsoft.com/dotnet/sdk:8.0")
        .with_mounted_cache(
            "/root/.nuget/packages",
            dag.cache_volume("global-nuget-cache"),
        )
    )
```

---

# 🧩 Função `test()`

A função `test()` abstrai toda a execução de testes automatizados.

---

## Implementação Simplificada

```python
def test(source):

    return (
        sdk_container()
        .with_directory("/src", source)
        .with_workdir("/src")
        .with_exec(["dotnet", "test"])
    )
```

---

# 📦 Função `build_api()`

A função `build_api()` encapsula:

- Restore
- Build
- Publish
- Output padronizado
- Runtime corporativo

---

## Implementação Simplificada

```python
def build_api(source):

    return (
        sdk_container()
        .with_directory("/src", source)
        .with_workdir("/src")
        .with_exec(["dotnet", "publish", "-c", "Release"])
        .directory("/src/bin/Release")
    )
```

---

# 💻 Consumo pela Squad

As squads não precisam implementar detalhes operacionais.

Elas apenas consomem capacidades da plataforma.

---

## Exemplo de Pipeline

```python
from dagger import dag


return (
    dag.dotnet()
    .test(source)
    .build_api(source)
)
```

---

# 🎯 Benefícios da Abstração

## ✅ Padronização Organizacional

Todas as squads utilizam:

- Mesma versão de SDK
- Mesmo cache
- Mesmo fluxo de build
- Mesmas políticas
- Mesmo comportamento operacional

---

## ⚡ Builds Mais Rápidas

O cache compartilhado reduz drasticamente:

- Restore de dependências
- Download de pacotes
- Tempo de build

---

## 🔒 Segurança Centralizada

As squads não precisam implementar:

- Hardening
- Policies
- Scans
- Regras de compliance

Tudo é injetado pela plataforma.

---

# 🔄 Estratégia de Pull Requests

Uma das principais vantagens do modelo modular é a separação clara entre:

- Testes rápidos
- Publicação final
- Deploy

---

# 🚀 Validação Rápida em PRs

Durante Pull Requests, normalmente executamos apenas:

```python
dag.dotnet().test(source)
```

Isso reduz drasticamente:

- Tempo de validação
- Consumo computacional
- Tempo de feedback

---

# 🧠 Fluxo Estratégico

```mermaid
graph TD

    PR["Pull Request"]
    Test["dotnet test"]
    Merge["Merge Main"]
    Publish["dotnet publish"]

    PR --> Test
    Test --> Merge
    Merge --> Publish
```

---

# ⚡ Benefícios Operacionais

| Estratégia | Resultado |
|---|---|
| Executar apenas testes no PR | Feedback rápido |
| Publicar apenas após merge | Menor custo |
| Cache compartilhado | Builds aceleradas |
| Encapsulamento | Menos toil |
| Reuso | Menos duplicação |

---

# 🛡️ Segurança por Design

O módulo foi desenhado para incorporar segurança nativamente.

Exemplos:

- Scans automatizados
- Dependências auditáveis
- Imagens padronizadas
- Hardening corporativo
- SBOM generation

---

# 🔖 Versionamento

As squads devem consumir versões explícitas do módulo.

```bash
dagger install github.com/company/platform/modules/dotnet@v1.4.0
```

!!! warning "Importante"
    Nunca utilize `@main` em ambientes produtivos.

Isso reduz:

- Blast radius
- Quebras inesperadas
- Mudanças não controladas

---

# 📚 Filosofia do Módulo

O módulo `.NET` existe para que squads foquem apenas em:

- Produto
- Negócio
- Features

Enquanto a plataforma cuida de:

- Engenharia de CI/CD
- Segurança
- Performance
- Governança
- Reuso

---

# 🚀 Resultado Final

Transformamos pipelines .NET em uma capability corporativa reutilizável.

!!! success "Resultado"
    As squads deixam de escrever scripts operacionais e passam a consumir engenharia pronta como produto interno.
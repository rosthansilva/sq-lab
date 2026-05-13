# 🚀 Onboarding de Squads

Este guia demonstra como integrar sua aplicação à nossa plataforma corporativa de CI/CD utilizando o Dagger SDK para Python.

O objetivo é permitir que squads adotem a plataforma em poucos minutos, utilizando um modelo padronizado de **Pipeline as Code**.

---

# 🎯 O Que Você Vai Ganhar

Ao integrar sua aplicação na plataforma, você passa a ter:

- ✅ Pipelines reproduzíveis localmente
- ✅ Caching corporativo compartilhado
- ✅ Segurança centralizada
- ✅ Build padronizado
- ✅ Menos YAML
- ✅ Menos scripts shell
- ✅ GitOps
- ✅ Independência de vendor

---

# 🧠 Modelo Operacional

A squad não precisa implementar:

- Restore
- Build
- Test
- Segurança
- Cache
- SDKs
- Containers

Tudo isso já é fornecido pelos módulos corporativos.

A responsabilidade da squad é apenas orquestrar o fluxo.

---

# 📦 Estrutura Recomendada

Recomendamos separar claramente:

- Código da aplicação
- Código da pipeline

---

## Estrutura Esperada

```text
.
├── app/
│   ├── src/
│   ├── tests/
│   └── ...
│
├── pipeline/
│   ├── main.py
│   └── dagger.json
│
└── README.md
```

!!! info "Importante"
    A pasta `pipeline/` representa a camada de Application Layer da plataforma.

---

# 1️⃣ Passo 1 — Separar Diretórios

Crie a estrutura recomendada:

```bash
mkdir app
mkdir pipeline
```

---

# 2️⃣ Passo 2 — Inicializar o Dagger

Entre na pasta da pipeline:

```bash
cd pipeline
```

Inicialize o projeto Dagger:

```bash
dagger init --name squad_pipeline --sdk python
```

---

## Resultado Esperado

```text
pipeline/
├── dagger.json
├── main.py
└── requirements.txt
```

---

# 3️⃣ Passo 3 — Instalar o Módulo Corporativo

Agora instale o módulo corporativo correspondente à stack da aplicação.

---

## Exemplo — Módulo `.NET`

```bash
dagger install github.com/company/platform/modules/dotnet@v1.0.0
```

!!! success "GitOps"
    A plataforma é consumida diretamente via Git e versionada através de tags semânticas.

---

# 🔖 Versionamento Seguro

Sempre utilize versões explícitas.

✅ Correto:

```bash
dagger install github.com/company/platform/modules/dotnet@v1.0.0
```

❌ Evite:

```bash
dagger install github.com/company/platform/modules/dotnet@main
```

---

## Por que evitar `@main`?

Utilizar tags reduz o blast radius organizacional.

Isso garante:

- Reprodutibilidade
- Controle de rollout
- Atualizações previsíveis
- Segurança operacional

---

# 4️⃣ Passo 4 — Criar o Pipeline Declarativo

Agora vamos criar o arquivo `main.py`.

A squad apenas orquestra capacidades já prontas da plataforma.

---

# ✨ Exemplo Completo

```python
import dagger

from dagger import dag
from dagger import function
from dagger import object_type


@object_type
class SquadPipeline:
    """Pipeline corporativa da squad."""

    @function
    def ci(
        self,
        source: dagger.Directory,
    ) -> dagger.Directory:
        """
        Executa build e testes.
        """

        return (
            dag.dotnet()
            .build_api(
                source=source,
                sdk_version="8.0",
            )
        )
```

---

# 🧠 O Que Está Acontecendo?

A plataforma automaticamente:

- Injeta o SDK correto
- Configura cache corporativo
- Executa restore
- Compila a aplicação
- Publica artefatos
- Aplica políticas organizacionais

Tudo isso sem YAML customizado.

---

# ⚡ Fluxo Declarativo

```mermaid
graph TD

    Squad["Squad Pipeline"]
    Dotnet["Corporate Dotnet Module"]
    Core["Corporate Core"]
    Engine["Dagger Engine"]

    Squad --> Dotnet
    Dotnet --> Core
    Core --> Engine
```

---

# 5️⃣ Passo 5 — Executar Localmente

Agora execute sua pipeline localmente.

---

## Executar Build

```bash
dagger -m ./pipeline call ci \
  --source ./app \
  export --path ./dist
```

---

## Resultado Esperado

```text
./dist
└── artifacts...
```

---

# 💻 Developer Experience

Toda a pipeline roda localmente de forma idêntica ao CI remoto.

!!! success "Benefício"
    Você consegue validar sua pipeline antes mesmo de abrir um Pull Request.

---

# 📚 Autodocumentação da CLI

O Dagger gera documentação automaticamente.

---

## Listar funções disponíveis

```bash
dagger -m ./pipeline functions
```

---

## Ver detalhes de uma função

```bash
dagger -m ./pipeline call ci --help
```

---

# 🔍 Exemplo de Saída

```text
FUNCTIONS

    ci
        Executa build e testes
```

---

# 🧪 Executando Apenas Testes

Você pode expor funções menores para acelerar Pull Requests.

---

## Exemplo

```python
@function
def test(
    self,
    source: dagger.Directory,
):

    return (
        dag.dotnet()
        .test(source)
    )
```

---

# 🚀 Fluxo Recomendado

| Etapa | Estratégia |
|---|---|
| Pull Request | Executar apenas testes |
| Merge na Main | Executar publish completo |
| Release | Executar deploy |

---

# ⚡ Benefícios Operacionais

## ✅ Menos Toil

As squads deixam de escrever:

- Scripts shell
- YAML complexos
- Configuração de cache
- Hardening
- Configuração de SDK

---

## ✅ Segurança Centralizada

A plataforma injeta:

- Policies
- Hardening
- Scans
- Compliance

---

## ✅ Reuso Organizacional

Todas as squads utilizam:

- Mesmo padrão
- Mesmo runtime
- Mesmo fluxo operacional

---

# 🛡️ Boas Práticas

!!! warning "Recomendação"
    Nunca implemente lógica operacional diretamente na pipeline da squad.

A pipeline deve conter apenas:

- Orquestração
- Sequenciamento
- Fluxo declarativo

Toda engenharia deve residir nos módulos corporativos.

---

# 📚 Próximos Passos

Agora que sua squad está integrada:

1. Explore os módulos corporativos
2. Entenda a arquitetura da plataforma
3. Padronize seus fluxos
4. Execute pipelines localmente
5. Adote GitOps para versionamento

---

# 🚀 Resultado Final

Sua squad agora consome uma plataforma corporativa de engenharia pronta para:

- Escalabilidade
- Governança
- Segurança
- Reuso
- Alta produtividade

!!! success "Parabéns"
    Você agora está utilizando Pipeline as Code de forma padronizada e governável dentro da organização.
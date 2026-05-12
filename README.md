# 🚀 Dagger CI/CD Platform: Arquitetura de Monolito Modular

Bem-vindo ao repositório central da nossa Plataforma de CI/CD. Este projeto utiliza o **Dagger (Python SDK)** para transformar nossos pipelines de entrega em código de software real, testável e agnóstico de provedor de CI.

## 🎯 Visão Geral e Propósito

Historicamente, pipelines de CI/CD sofrem com alto acoplamento às ferramentas (YAMLs complexos no GitLab/GitHub/Jenkins) e duplicação de código entre as squads.

O objetivo desta plataforma é fornecer uma **Engine de CI Centralizada**, baseada em princípios de Domain-Driven Design (DDD). Nós encapsulamos a complexidade de compilação, injeção de segredos e análises de segurança (Shift-Left) em módulos reutilizáveis.

**Principais Benefícios:**

* **Redução de Toil:** Squads não precisam reinventar a roda para compilar um projeto .NET ou Node.js.
* **Agnosticismo:** A lógica reside no Dagger. O pipeline pode ser executado localmente na máquina do desenvolvedor com o mesmo comportamento do servidor de CI.
* **Governança Segura:** Atualizações em ferramentas de segurança (ex: Trivy, SonarQube) são feitas em um único lugar e propagadas com controle de versão.

---

## 🏗️ Arquitetura do Projeto

Adotamos a estrutura de **Monolito Modular**. O repositório está dividido em três camadas lógicas baseadas no nível de responsabilidade e domínio:

```bash
dagger-corp-platform/
├── core/                        # 1. CORE DOMAIN (Fundação DevSecOps)
│   ├── dagger.json
│   └── src/main.py              # Gestão de Secrets, Autenticação Cloud, Notificações.
├── modules/                     # 2. BOUNDED CONTEXTS (Domínios de Tecnologia)
│   ├── dotnet/                  # Abstração de Build, Restore e Cache do ecossistema C#
│   ├── python/                  # Abstração de ferramentas como Poetry/Uv/Pytest
│   └── security/                # Módulo transversal de SAST/DAST e compliance
└── squads/                      # 3. APPLICATION LAYER (Adoção pelas equipes)
    ├── payments-api/            # Consome modules/dotnet e modules/security
    └── fraud-service/           # Consome modules/python

```

### 1. Core Domain (`/core`)

A base da plataforma. Contém as integrações mais críticas da empresa, operando de forma invisível para as squads. Nenhuma squad altera este diretório diretamente.

### 2. Módulos de Tecnologia (`/modules`)

Onde a engenharia de plataforma define "como" compilar cada linguagem. O módulo `dotnet`, por exemplo, define a imagem Docker oficial, gerencia o cache do NuGet e padroniza os comandos do MSBuild.

### 3. Camada de Aplicação (`/squads`)

Onde o valor de negócio é entregue. As squads apenas invocam os módulos construídos pela plataforma, passando seus respectivos diretórios de código fonte como parâmetro.

---

## 🔄 Ciclo de Vida e Governança

Nossa plataforma é tratada como um produto. Para garantir a estabilidade para todas as squads, adotamos as seguintes práticas:

### Trunk-Based Development & GitOps

* Todo o desenvolvimento da engine da plataforma ocorre na branch `main`.
* Alterações nos módulos de tecnologia (`/modules`) são rigorosamente revisadas e testadas automaticamente pelo próprio Dagger antes do merge.

### Versionamento Seguro (Blast Radius)

As squads consomem os módulos da plataforma através de tags Git. Isso significa que se a plataforma lançar uma atualização com *breaking changes* (ex: `v2.0.0` do módulo .NET), os pipelines das squads não quebrarão, pois continuarão ancorados na versão `v1.x` até que planejem a migração.

**Exemplo de consumo por uma Squad via CLI:**

```bash
# A squad instala o módulo específico e seguro no seu próprio contexto
dagger install github.com/sq-green/dagger-corp-platform/modules/dotnet@v1.2.0

```

---

## 💻 Developer Experience (DevEx)

Para o desenvolvedor da squad, a experiência é extremamente simples e fluida.

**Exemplo de uso em um projeto (Python):**

```python
import dagger
from dagger import dag, function, object_type

@object_type
class Pipeline:
    @function
    async def ci(self, source: dagger.Directory) -> str:
        # 1. Usa o construtor padrão da empresa para .NET
        app = dag.dotnet(source=source, sdk_version="8.0")
        
        # 2. Roda testes e faz o build
        await app.test()
        artefato = app.publish()
        
        # 3. Garante o compliance de segurança transversal
        await dag.security().scan(artefato)
        
        return "Pipeline executado e validado com sucesso! ✅"

```

**Para rodar localmente:**
O desenvolvedor precisa apenas estar no diretório do seu projeto e executar:

```bash
dagger call ci --source .

```

---

## 🚀 Primeiros Passos (Setup de Desenvolvimento)

Para os Engenheiros de Plataforma que irão contribuir com o core ou com novos módulos:

1. **Instale o Dagger CLI** na sua máquina local.
2. **Clone este repositório.**
3. **Navegue até o módulo desejado** (ex: `modules/dotnet`) e execute testes locais:
```bash
cd modules/dotnet
dagger functions  # Lista todas as capacidades do módulo

```



---

*Mantido com orgulho pelo time de Arquitetura e DevSecOps.*

---

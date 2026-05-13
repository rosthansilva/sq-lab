import dagger
from dagger import dag, function, object_type

@object_type
class Dotnet:
    """🎯 Módulo Corporativo de CI para Ecossistema .NET (C# / F#).
    
    Padroniza a compilação, testes e validação de qualidade de código
    para todas as squads que utilizam .NET, garantindo compliance de segurança.
    """

    @function
    def test(self, source: dagger.Directory, sdk_version: str = "8.0") -> str:
        """Executa apenas os testes unitários da aplicação (Ideal para PRs rápidos).

        Monta o cache do NuGet para evitar downloads desnecessários e 
        isola a execução dos testes.

        Args:
            source: O diretório contendo o código-fonte (.sln ou .csproj).
            sdk_version: Versão do SDK da Microsoft (padrão: 8.0).
        """
        nuget_cache = dag.core().global_cache("nuget")

        # Retorna o stdout (logs) da execução dos testes
        return (
            dag.container()
            .from_(f"mcr.microsoft.com/dotnet/sdk:{sdk_version}")
            .with_mounted_cache("/root/.nuget/packages", nuget_cache)
            .with_directory("/src", source)
            .with_workdir("/src")
            .with_exec(["dotnet", "test", "--logger", "console"])
            .stdout()
        )

    @function
    def build_api(self, source: dagger.Directory, sdk_version: str = "8.0") -> dagger.Directory:
        """Compila a aplicação para Produção (Release Mode).

        Gera os binários otimizados prontos para serem empacotados em
        uma imagem Docker de runtime (Distroless/Alpine).

        Args:
            source: O diretório contendo o código-fonte.
            sdk_version: Versão do SDK (Deve ser homologada pelo time de Arquitetura).
        """
        nuget_cache = dag.core().global_cache("nuget")

        return (
            dag.container()
            .from_(f"mcr.microsoft.com/dotnet/sdk:{sdk_version}")
            .with_mounted_cache("/root/.nuget/packages", nuget_cache)
            .with_directory("/src", source)
            .with_workdir("/src")
            # Restaura dependências explicitamente
            .with_exec(["dotnet", "restore"])
            # Publica sem re-restaurar (mais rápido)
            .with_exec(["dotnet", "publish", "-c", "Release", "--no-restore", "-o", "/app/out"])
            .directory("/app/out")
        )

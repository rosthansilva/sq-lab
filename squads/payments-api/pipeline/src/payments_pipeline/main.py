import dagger
from dagger import dag, function, object_type

@object_type
class PaymentsPipeline:
    """💸 Pipeline de Integração Contínua da Squad de Pagamentos."""

    @function
    async def pr_check(self, source: dagger.Directory) -> str:
        """Validação rápida para Pull Requests (Roda apenas testes)."""
        
        # Consome o método 'test' da plataforma
        logs = await dag.dotnet().test(source=source, sdk_version="8.0")
        return f"✅ PR Check aprovado! Logs:\n{logs}"

    @function
    def release(self, source: dagger.Directory) -> dagger.Directory:
        """Gera o binário final de produção."""
        
        # Consome o método de build da plataforma
        return dag.dotnet().build_api(source=source, sdk_version="8.0")

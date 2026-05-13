import dagger
from dagger import dag, function, object_type

@object_type
class Core:
    """🛠️  Módulo Foundation: Utilitários globais de infraestrutura da empresa.
    
    Este módulo não compila código, mas fornece os blocos de construção 
    seguros (caches, injeção de segredos do Vault) para outros módulos.
    """

    @function
    def global_cache(self, name: str) -> dagger.CacheVolume:
        """Fornece um volume de cache padronizado e isolado para a plataforma.

        Ao usar este método, evitamos colisões de cache entre diferentes
        tecnologias (ex: NuGet vs NPM) e garantimos que os builds sejam
        rápidos em qualquer runner (GitLab, GitHub, Local).

        Args:
            name: O identificador único do cache (ex: 'nuget', 'npm-modules').
        """
        return dag.cache_volume(f"sq-lab-cache-{name}")

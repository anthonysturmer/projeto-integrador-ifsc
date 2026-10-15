<!--========================================================================================================
=== AQUI A IA FOI UTILIZADA PARA MELHORAR A APARÊNCIA DOS CARDS, TORNA-LOS REPONSIVOS E PARA FAZER A API: 
=========================================================================================================-->


<script>
    import floripa from "../assets/floripa.jpg";

    let posts = $state([])

    let erro = $state("");
    
    let favoritos =  $state([]);

    let { current_section } = $props()

    const token = localStorage.getItem("access_token");



    const API_URL = import.meta.env.DEV
        ? "http://127.0.0.1:8000"
        : "";

async function carregar_posts(categoria) {
    const token = localStorage.getItem("access_token");

    if (categoria === "favoritos" && !token) {
        posts = [];
        favoritos = [];
        alert("Faça login para ver seus favoritos.");
        return;
    }

    const rota = categoria === "favoritos"
        ? "/api/favoritos"
        : `/api/cards/${categoria}`;

    try {
        const resposta = await fetch(`${API_URL}${rota}`, {
            headers: categoria === "favoritos"
                ? { Authorization: `Bearer ${token}` }
                : {}
        });

        const dados = await resposta.json();

        if (!resposta.ok) {
            throw new Error(dados.detail || "Erro ao carregar os cards.");
        }

        posts = dados;


        if (categoria === "favoritos") {
            favoritos = dados.map(
                post => `${post.categoria}:${post.id}`
            );
        } else if (token) {
            const respostaFavoritos = await fetch(
                `${API_URL}/api/favoritos`,
                {
                    headers: {
                        Authorization: `Bearer ${token}`
                    }
                }
            );

            if (!respostaFavoritos.ok) {
                throw new Error("Erro ao carregar os favoritos.");
            }

            const dadosFavoritos = await respostaFavoritos.json();

            favoritos = dadosFavoritos.map(
                post => `${post.categoria}:${post.id}`
            );
        } else {
            favoritos = [];
        }

        erro = "";
    } catch (error) {
        posts = [];
        erro = error.message || "Erro ao conectar com o servidor.";
    }
}


async function favoritar(post) {
    const token = localStorage.getItem("access_token");

    if (!token) {
        alert("Faça login para adicionar aos favoritos!");
        return;
    }
    const categoria = current_section === "favoritos"
        ? post.categoria
        : current_section;

    const identificador = `${categoria}:${post.id}`;
    const jaFavoritado = favoritos.includes(identificador);

    try {
        const resposta = await fetch(
            jaFavoritado
                ? `${API_URL}/api/favoritos/${categoria}/${post.id}`
                : `${API_URL}/api/favoritos`,
            {
                method: jaFavoritado ? "DELETE" : "POST",
                headers: {
                    "Content-Type": "application/json",
                    "Authorization": `Bearer ${token}`
                },
                ...(!jaFavoritado && {
                    body: JSON.stringify({
                        categoria,
                        card_id: post.id
                    })
                })
            }
        );

        const dados = await resposta.json().catch(() => ({}));

        if (!resposta.ok) {
            throw new Error(
                dados.detail || "Não foi possível atualizar o favorito."
            );
        }

        if (jaFavoritado) {
            favoritos = favoritos.filter(
                item => item !== identificador
            );


            if (current_section === "favoritos") {
                posts = posts.filter(item => item.id !== post.id);
            }
        } else {
            favoritos = [...favoritos, identificador];
        }

    } catch (error) {
        alert(error.message || "Erro ao conectar com o servidor.");
    }
}





    $effect(() => {
        carregar_posts(current_section);
    });


    function eh_favorito(post) {
      const categoria = current_section === "favoritos"
        ? post.categoria
        : current_section;

    return favoritos.includes(`${categoria}:${post.id}`);      
    }

</script>


<section>
{#if current_section === "praias"}

    <div class="top-buttons">
        <button>Todos</button>
        <button>Norte</button>
        <button>Leste</button>
        <button>Sul</button>
    </div>

{:else if current_section === "parques"}

    <div class="top-buttons">
        <button>Todos</button>
        <button>Gratuito</button>
        <button>Natureza</button>
    </div>

{:else if current_section === "historicos"}

    <div class="top-buttons">
        <button>Todos</button>
        <button>Gratuito</button>
        <button>Pago</button>
    </div>

{:else if current_section === "trilhas"}

    <div class="top-buttons">
        <button>Todos</button>
        <button>Fácil</button>
        <button>Média</button>
        <button>Difícil</button>
    </div>

{:else if current_section === "gastronomia"}

    <div class="top-buttons">
        <button>Todos</button>
        <button>Restaurantes</button>
        <button>Cafés</button>
        <button>Bares</button>
        <button>Vegano</button>
    </div>

{:else if current_section === "hospedagem"}

    <div class="top-buttons">
        <button>Todos</button>
        <button>Hotéis</button>
        <button>Pousadas</button>
        <button>Hostels</button>
        <button>Resorts</button>
    </div>


{:else if current_section === "favoritos"}

    <p>Favoritos</p>

{:else if current_section === "sobre"}

<h2>Sobre o Guia Floripa</h2>

    <p>
        Este projeto foi desenvolvido para o curso técnico de Informática para Internet do 
        IFSC. O objetivo do Guia é apresentar informações sobre Florianópolis e apoiar turistas 
        na descoberta da ilha.
    </p>

    <img  src={floripa}>

    <h3>Créditos:</h3>
    
    <ul class="creditos-lista">
        <li>Anthony Gabriel Stürmer</li>
        <li>Macineide Tavares</li>
    </ul>


{/if}


    {#each posts as post}
    
    <div class="card">
        <div class="card-image">
            <img src="{post.imagem}" alt="florianópolis">
        </div>

        <div class="card-content">
            <h2>{post.titulo}</h2>
            <p class="location">• {post.localizacao}</p>
            <p class="description">
                {post.descricao}
            </p>

            <div class="tags">
            {#each post.tag as tag}
                <span> {tag}</span>             
            {/each}

            </div>
        </div>
        <button 
        class="botao-favorito" 
        title="Adicionar aos favoritos"
        onclick={() => favoritar(post)}>

            <svg
                class="hearth-icon"
                class:favoritado={eh_favorito(post)}
                xmlns="http://www.w3.org/2000/svg"
                viewBox="0 0 24 24"
                fill={eh_favorito(post) ? "currentColor" : "none"}
                stroke="currentColor"
                stroke-width="2"
                stroke-linecap="round"
                stroke-linejoin="round"
            >
                <path d="M2 9.5a5.5 5.5 0 0 1 9.591-3.676.56.56 0 0 0 .818 0A5.49 5.49 0 0 1 22 9.5c0 2.29-1.5 4-3 5.5l-5.492 5.313a2 2 0 0 1-3 .019L5 15c-1.5-1.5-3-3.2-3-5.5"/>
            </svg>

        </button>
    </div>

    {/each}





</section>


<style>

.hearth-icon {
    width: 24px;
    height: 24px;
    color: rgb(90, 90, 90);
    transition:
        transform 0.2s ease,

}

.hearth-icon.favoritado {
    color: #e5484d;
}

.botao-favorito:hover .hearth-icon{
    transform: translateY(-2px);
}

.botao-favorito {
    position: absolute;
    right: 20px;
    bottom: 20px;
    background-color: transparent;
    border: 0px solid white;
}

section {
    width: min(90%, 700px);
    margin: 80px auto 40px;

    display: flex;
    flex-direction: column;
    gap: 16px;
}



.top-buttons {
    display: flex;
    gap: 8px;

    overflow-x: auto;
    padding: 2px 2px 8px;

    scrollbar-width: none;
}

.top-buttons::-webkit-scrollbar {
    display: none;
}

.top-buttons button {
    flex-shrink: 0;

    height: 36px;
    padding: 0 18px;

    border: 1px solid #d8d8d8;
    border-radius: 999px;

    background: white;

    font-size: 0.9rem;
    color: #333;

    cursor: pointer;

    transition:
        background-color 0.15s,
        border-color 0.15s,
        transform 0.15s;
}

.top-buttons button:hover {
    background-color: #f2f5f8;
    border-color: #b8b8b8;
}

.top-buttons button:active {
    transform: scale(0.97);
}



.card {
    width: 100%;

    display: flex;
    align-items: stretch;
    position: relative;
    padding: 0;

    overflow: hidden;

    border: 1px solid #dedede;
    border-radius: 22px;

    background: white;

    box-shadow:
        0 2px 5px rgba(0, 0, 0, 0.06),
        0 8px 25px rgba(0, 0, 0, 0.05);

    text-align: left;

    transition:
        transform 0.18s ease,
        box-shadow 0.18s ease;
}
/*
.card:hover {
    transform: translateY(-2px);

    box-shadow:
        0 4px 10px rgba(0, 0, 0, 0.08),
        0 12px 30px rgba(0, 0, 0, 0.08);
}*/



.card-image {
    width: 190px;
    min-width: 190px;

    overflow: hidden;
}

.card-image img {
    width: 100%;
    height: 100%;

    display: block;

    object-fit: cover;

    transition: transform 0.3s ease;
}
/*
.card:hover .card-image img {
    transform: scale(1.04);
}*/


.card-content {
    flex: 1;

    padding: 18px 20px;

    display: flex;
    flex-direction: column;

    min-width: 0;
}

.card-content h2 {
    margin: 0 0 5px;

    font-size: 1.15rem;
    font-weight: 700;

    color: #17212b;
}

.location {
    margin: 0 0 10px;

    font-size: 0.82rem;

    color: #6f7780;
}

.description {
    margin: 0;
    max-width: 90%;
    font-size: 0.9rem;
    line-height: 1.45;

    color: #555;
}

.tags {
    display: flex;
    gap: 6px;

    margin-top: 14px;

    flex-wrap: wrap;
}

.tags span {
    padding: 5px 10px;

    border-radius: 999px;

    background: #eef4f8;

    font-size: 0.72rem;
    font-weight: 600;

    color: #31556d;
}

@media (max-width: 600px) {

    section {
        width: calc(100% - 28px);
        margin-top: 70px;
        gap: 12px;
    }

    .card {
        flex-direction: column;
        border-radius: 20px;
    }

    .card-image {
        width: 100%;
        min-width: 0;

        height: 180px;
    }

    .card-content {
        padding: 16px;
    }

    .card-content h2 {
        font-size: 1.05rem;
    }

    .description {
        font-size: 0.85rem;
        max-width: 100%;
        margin-bottom: 20px
    }

}

</style>
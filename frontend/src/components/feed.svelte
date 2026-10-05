<!--======================================================================================  
=== AQUI A IA FOI UTILIZADA PARA MELHORAR A APARÊNCIA DOS CARDS, E TORNA-LOS REPONSIVOS: 
========================================================================================-->


<script>
  import { onMount } from "svelte";


    let posts = $state([])
    let { current_section } = $props()


    async function  carregar_posts() {

        const resposta = await fetch(`/${current_section}.json`)
        posts = await resposta.json()
        
    }

    onMount(carregar_posts())
</script>


<section>

{#if current_section === "turismo"}

    <div class="top-buttons">
        <button>Todos</button>
        <button>Praias</button>
        <button>Natureza</button>
        <button>História</button>
        <button>Família</button>
    </div>

{:else if current_section === "hospedagem"}

    <div class="top-buttons">
        <button>Todos</button>
        <button>Hotéis</button>
        <button>Pousadas</button>
        <button>Hostels</button>
        <button>Casas</button>
    </div>

{:else if current_section === "gastronomia"}

    <div class="top-buttons">
        <button>Todos</button>
        <button>Restaurantes</button>
        <button>Cafés</button>
        <button>Vegano</button>
        <button>Pizza</button>
        <button>Frutos do mar</button>
    </div>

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
        <button class="botao-favorito" title="favorito">

            <svg class="hearth-icon" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 9.5a5.5 5.5 0 0 1 9.591-3.676.56.56 0 0 0 .818 0A5.49 5.49 0 0 1 22 9.5c0 2.29-1.5 4-3 5.5l-5.492 5.313a2 2 0 0 1-3 .019L5 15c-1.5-1.5-3-3.2-3-5.5"/></svg>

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
    }

}

</style>
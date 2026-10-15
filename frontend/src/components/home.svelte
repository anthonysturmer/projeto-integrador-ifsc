
<script>
    let { opcao_escolhida } = $props();
</script>

<section>
    <header>
        <!--<img src="src/assets/florianopolis.jpg">-->

        <h1>Descubra Florianópolis</h1>

        <p>Tudo o que você precisa para aproveitar a ilha da magia.</p>

    </header>

    <main>
        <div>
            <button class="button-turismo" onclick={() => opcao_escolhida("praias") }>
                <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-parasol preview-icon"><path d="M12.5 11.134 18.196 21"/><path d="M20.425 5.299a10 10 0 0 0-16.941 9.78c.183.563.843.774 1.355.478L20.16 6.711c.512-.296.66-.973.264-1.413"/><path d="M21 21H3"/></svg>      
                <p>Prais</p>

            </button>

            <button class="button-turismo" onclick={() => opcao_escolhida("parques") }>
                <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-park preview-icon"><path d="M12 18h10"/><path d="M13.248 9.998A4.5 4.5 0 0 0 11.75 8.6V8a1 1 0 0 0-7.5 0 4.9 4.9 0 0 0 2.25 9H8"/><path d="m15 14-2 6"/><path d="m19 14 2 6"/><path d="M21 14h-8"/><path d="M8 20v-5.922a2 2 0 0 0-.586-1.414L6.5 11.75"/><path d="M9.205 12.795 8 14"/></svg>

                <p>Parques</p>

            </button>

        </div>



       <div>
            <button class="button-turismo" onclick={() => opcao_escolhida("historicos") }>

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-landmark preview-icon"><path d="M10 18v-7"/><path d="M11.119 2.205a2 2 0 0 1 1.762 0l7.84 3.846A.5.5 0 0 1 20.5 7h-17a.5.5 0 0 1-.22-.949z"/><path d="M14 18v-7"/><path d="M18 18v-7"/><path d="M3 22h18"/><path d="M6 18v-7"/></svg>
    <p>Históricos</p>

            </button>

            <button class="button-turismo" onclick={() => opcao_escolhida("trilhas") }>

                <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-trees preview-icon"><path d="M10 10v.2A3 3 0 0 1 8.9 16H5a3 3 0 0 1-1-5.8V10a3 3 0 0 1 6 0Z"/><path d="M7 16v6"/><path d="M13 19v3"/><path d="M12 19h8.3a1 1 0 0 0 .7-1.7L18 14h.3a1 1 0 0 0 .7-1.7L16 9h.2a1 1 0 0 0 .8-1.7L13 3l-1.4 1.5"/></svg>
                <p>Trilhas</p>

            </button>

        </div>



        <div>
            <button class="button-gastronomia"  onclick={() => opcao_escolhida("gastronomia") }>

                <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-chef-hat preview-icon"><path d="M17 21a1 1 0 0 0 1-1v-5.35c0-.457.316-.844.727-1.041a4 4 0 0 0-2.134-7.589 5 5 0 0 0-9.186 0 4 4 0 0 0-2.134 7.588c.411.198.727.585.727 1.041V20a1 1 0 0 0 1 1Z"/><path d="M6 17h12"/></svg>
                <p>Gastronomia</p>

            </button>
            <button class="button-hospedagem"  onclick={() => opcao_escolhida("hospedagem") }>

                <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-house preview-icon"><path d="M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8"/><path d="M3 10a2 2 0 0 1 .709-1.528l7-6a2 2 0 0 1 2.582 0l7 6A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/></svg>
                <p>Hospedagens</p>

            </button>
        </div>
    </main>



</section>

<style>




    h1 {
        margin: 0px;
        font-size: 44px;
        color: rgb(4, 63, 127);
        margin-bottom: -5px;
        font-weight: 800;

    }

    img {
        width: 100vw;
        position: absolute;

        z-index: -1;

    }

    section {

        width: 90%;
        max-width: 600px;

    }

    header {

        margin-top: 88px;
        margin-bottom: 40px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
    }

    header > p {

        font-weight: 600;
        font-size: 1.2rem;
        color: rgba(6, 25, 45, 0.616);
    }

    main {
        width: 100%;
        display: flex;
        justify-content: center;
        align-items: center;
        flex-direction: column;
        gap: 14px;
    }

    main > div {

        display: flex;
        width: 100%;
        gap: 14px;

    }


    main > div > button {

        flex: 1;
        width: 49%;
        display: flex;
        justify-content: center;
        align-items: center;
        gap: 24px;
        flex-direction: column;
        aspect-ratio: 1/0.9;
        border: 0px solid black;
        border-radius: 24px;
        background-color: white;
        box-shadow: rgba(0, 0, 0, 0.16) 0px 1px 4px;
        border: 1px solid rgb(209, 209, 209);

        
    } 

    main > div > button:hover {
        background-color: rgb(246, 246, 246);
    }
    
    main > div > button > svg {

        width: 34%;
        margin-bottom: 0px;
        

    }

    @media (max-width: 600px) {
  
    main > div > button > svg {

        width: 34%;
        margin-bottom: -20px;
        margin-top: 10px;
        

    }

}

    main > div > button > p {

        font-weight: 700;
        font-size: 1rem;
    }



    .button-turismo svg {
        color: rgb(35, 89, 181);
    }

    .button-roteiro svg {
        color: rgb(5, 198, 137);
    }

    .button-gastronomia svg {
         color: rgb(35, 89, 181);
    }

    .button-hospedagem svg {
         color: rgb(35, 89, 181);
    }

    .button-evento svg {
        color: rgb(255, 0, 51);
    }

    .button-transporte svg {
        color: rgb(0, 123, 255);
    }


</style>

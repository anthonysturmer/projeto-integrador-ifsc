
<script>
    let { opcao_escolhida } = $props();
</script>

<section>
    <header>
        <!--<img src="src/assets/florianopolis.jpg">-->

        <h1>    Descubra Florianópolis</h1>

        <p>Tudo o que você precisa para aproveitar a ilha da magia.</p>

    </header>

    <main>
        <div>
            <button class="button-turismo" onclick={() => opcao_escolhida("turismo") }>

                <svg xmlns="http://www.w3.org/2000/svg"  viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-map-pin preview-icon"><path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"/><circle cx="12" cy="10" r="3"/></svg>
                <p>Turismo</p>

            </button>
            <button class="button-roteiro"  onclick={() => opcao_escolhida("roteiros") }>

                <svg xmlns="http://www.w3.org/2000/svg"  viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-map preview-icon"><path d="M14.106 5.553a2 2 0 0 0 1.788 0l3.659-1.83A1 1 0 0 1 21 4.619v12.764a1 1 0 0 1-.553.894l-4.553 2.277a2 2 0 0 1-1.788 0l-4.212-2.106a2 2 0 0 0-1.788 0l-3.659 1.83A1 1 0 0 1 3 19.381V6.618a1 1 0 0 1 .553-.894l4.553-2.277a2 2 0 0 1 1.788 0z"/><path d="M15 5.764v15"/><path d="M9 3.236v15"/></svg>
                <p>Roteiros</p>

            </button>

        </div>

        <div>
            <button class="button-gastronomia"  onclick={() => opcao_escolhida("gastronomia") }>

                <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-chef-hat preview-icon"><path d="M17 21a1 1 0 0 0 1-1v-5.35c0-.457.316-.844.727-1.041a4 4 0 0 0-2.134-7.589 5 5 0 0 0-9.186 0 4 4 0 0 0-2.134 7.588c.411.198.727.585.727 1.041V20a1 1 0 0 0 1 1Z"/><path d="M6 17h12"/></svg>
                <p>Gastronomia</p>

            </button>
            <button class="button-hospedagem"  onclick={() => opcao_escolhida("hospedagem") }>

                <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-house preview-icon"><path d="M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8"/><path d="M3 10a2 2 0 0 1 .709-1.528l7-6a2 2 0 0 1 2.582 0l7 6A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/></svg>
                <p>Hospedagens</p>

            </button>
        </div>

        <div>
            <button class="button-evento"  onclick={() => opcao_escolhida("eventos") }>
                
                <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-calendar-fold preview-icon"><path d="M16 2v3"/><path d="M21 15V5a2 2 0 00-2-2H5a2 2 0 00-2 2v14a2 2 0 002 2h10v-5a1 1 0 011-1za2.4 2.4 0 01-.706 1.706l-3.588 3.588A2.4 2.4 0 0115 21"/><path d="M3 9h18"/><path d="M8 2v3"/></svg>
                <p>Eventos</p>

            </button>
            <button class="button-transporte"  onclick={() => opcao_escolhida("transporte") }>

                <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-bus preview-icon"><path d="M8 6v6"/><path d="M15 6v6"/><path d="M2 12h19.6"/><path d="M18 18h3s.5-1.7.8-2.8c.1-.4.2-.8.2-1.2 0-.4-.1-.8-.2-1.2l-1.4-5C20.1 6.8 19.1 6 18 6H4a2 2 0 0 0-2 2v10h3"/><circle cx="7" cy="18" r="2"/><path d="M9 18h5"/><circle cx="16" cy="18" r="2"/></svg>
                <p>Transporte</p>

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
        color: rgb(218, 153, 62);
    }

    .button-hospedagem svg {
        color: rgb(187, 0, 255);
    }

    .button-evento svg {
        color: rgb(255, 0, 51);
    }

    .button-transporte svg {
        color: rgb(0, 123, 255);
    }


</style>

<!--
<script>
    let { opcao_escolhida } = $props();
</script>

<section>

    <header>
        <div class="eyebrow">
            <span></span>
            GUIA FLORIPA
        </div>

        <h1>
            Descubra<br>
            <strong>Florianópolis</strong>
        </h1>

        <p>
            Tudo o que você precisa para explorar a ilha,
            encontrar lugares incríveis e aproveitar cada momento.
        </p>
    </header>


    <main>

        <button
            class="category-card turismo"
            onclick={() => opcao_escolhida("turismo")}
        >
            <div class="icon-container">
                <svg
                    xmlns="http://www.w3.org/2000/svg"
                    viewBox="0 0 24 24"
                    fill="none"
                    stroke="currentColor"
                    stroke-width="1.8"
                    stroke-linecap="round"
                    stroke-linejoin="round"
                >
                    <path d="M20 10c0 4.993-5.539 10.193-7.399 11.799a1 1 0 0 1-1.202 0C9.539 20.193 4 14.993 4 10a8 8 0 0 1 16 0"/>
                    <circle cx="12" cy="10" r="3"/>
                </svg>
            </div>

            <div class="card-text">
                <h2>Turismo</h2>
                <p>Descubra praias, trilhas e lugares imperdíveis.</p>
            </div>

            <span class="arrow">→</span>
        </button>


        <button
            class="category-card roteiros"
            onclick={() => opcao_escolhida("roteiros")}
        >
            <div class="icon-container">
                <svg
                    xmlns="http://www.w3.org/2000/svg"
                    viewBox="0 0 24 24"
                    fill="none"
                    stroke="currentColor"
                    stroke-width="1.8"
                    stroke-linecap="round"
                    stroke-linejoin="round"
                >
                    <path d="M14.106 5.553a2 2 0 0 0 1.788 0l3.659-1.83A1 1 0 0 1 21 4.619v12.764a1 1 0 0 1-.553.894l-4.553 2.277a2 2 0 0 1-1.788 0l-4.212-2.106a2 2 0 0 0-1.788 0l-3.659 1.83A1 1 0 0 1 3 19.381V6.618a1 1 0 0 1 .553-.894l4.553-2.277a2 2 0 0 1 1.788 0z"/>
                    <path d="M15 5.764v15"/>
                    <path d="M9 3.236v15"/>
                </svg>
            </div>

            <div class="card-text">
                <h2>Roteiros</h2>
                <p>Planeje passeios para aproveitar melhor o seu tempo.</p>
            </div>

            <span class="arrow">→</span>
        </button>


        <button
            class="category-card gastronomia"
            onclick={() => opcao_escolhida("gastronomia")}
        >
            <div class="icon-container">
                <svg
                    xmlns="http://www.w3.org/2000/svg"
                    viewBox="0 0 24 24"
                    fill="none"
                    stroke="currentColor"
                    stroke-width="1.8"
                    stroke-linecap="round"
                    stroke-linejoin="round"
                >
                    <path d="M17 21a1 1 0 0 0 1-1v-5.35c0-.457.316-.844.727-1.041a4 4 0 0 0-2.134-7.589 5 5 0 0 0-9.186 0 4 4 0 0 0-2.134 7.588c.411.198.727.585.727 1.041V20a1 1 0 0 0 1 1Z"/>
                    <path d="M6 17h12"/>
                </svg>
            </div>

            <div class="card-text">
                <h2>Gastronomia</h2>
                <p>Restaurantes, cafés e sabores para experimentar.</p>
            </div>

            <span class="arrow">→</span>
        </button>


        <button
            class="category-card hospedagem"
            onclick={() => opcao_escolhida("hospedagem")}
        >
            <div class="icon-container">
                <svg
                    xmlns="http://www.w3.org/2000/svg"
                    viewBox="0 0 24 24"
                    fill="none"
                    stroke="currentColor"
                    stroke-width="1.8"
                    stroke-linecap="round"
                    stroke-linejoin="round"
                >
                    <path d="M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8"/>
                    <path d="M3 10a2 2 0 0 1 .709-1.528l7-6a2 2 0 0 1 2.582 0l7 6A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>
                </svg>
            </div>

            <div class="card-text">
                <h2>Hospedagem</h2>
                <p>Encontre lugares para ficar em diferentes regiões da ilha.</p>
            </div>

            <span class="arrow">→</span>
        </button>


        <button
            class="category-card eventos"
            onclick={() => opcao_escolhida("eventos")}
        >
            <div class="icon-container">
                <svg
                    xmlns="http://www.w3.org/2000/svg"
                    viewBox="0 0 24 24"
                    fill="none"
                    stroke="currentColor"
                    stroke-width="1.8"
                    stroke-linecap="round"
                    stroke-linejoin="round"
                >
                    <path d="M16 2v3"/>
                    <path d="M21 15V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10v-5a1 1 0 0 1 1-1z"/>
                    <path d="M3 9h18"/>
                    <path d="M8 2v3"/>
                </svg>
            </div>

            <div class="card-text">
                <h2>Eventos</h2>
                <p>Veja o que está acontecendo pela cidade.</p>
            </div>

            <span class="arrow">→</span>
        </button>


        <button
            class="category-card transporte"
            onclick={() => opcao_escolhida("transporte")}
        >
            <div class="icon-container">
                <svg
                    xmlns="http://www.w3.org/2000/svg"
                    viewBox="0 0 24 24"
                    fill="none"
                    stroke="currentColor"
                    stroke-width="1.8"
                    stroke-linecap="round"
                    stroke-linejoin="round"
                >
                    <path d="M8 6v6"/>
                    <path d="M15 6v6"/>
                    <path d="M2 12h19.6"/>
                    <path d="M18 18h3s.5-1.7.8-2.8c.1-.4.2-.8.2-1.2 0-.4-.1-.8-.2-1.2l-1.4-5C20.1 6.8 19.1 6 18 6H4a2 2 0 0 0-2 2v10h3"/>
                    <circle cx="7" cy="18" r="2"/>
                    <path d="M9 18h5"/>
                    <circle cx="16" cy="18" r="2"/>
                </svg>
            </div>

            <div class="card-text">
                <h2>Transporte</h2>
                <p>Descubra como se locomover pela ilha.</p>
            </div>

            <span class="arrow">→</span>
        </button>

    </main>

</section>


<style>

    section {
        width: min(90%, 760px);
        margin: 0 auto;
        padding: 100px 0 50px;
    }


    /* =========================
       CABEÇALHO
    ========================= */

    header {
        margin-bottom: 42px;
    }

    .eyebrow {
        display: flex;
        align-items: center;
        gap: 9px;

        margin-bottom: 18px;

        font-size: 0.78rem;
        font-weight: 800;
        letter-spacing: 0.14em;

        color: #6f7e8b;
    }

    .eyebrow span {
        width: 8px;
        height: 8px;

        border-radius: 50%;

        background: #1677ff;
        box-shadow: 0 0 0 5px rgba(22, 119, 255, 0.10);
    }


    h1 {
        margin: 0;

        font-size: clamp(2.5rem, 7vw, 4.3rem);
        line-height: 0.98;
        letter-spacing: -0.045em;

        font-weight: 800;

        color: #17324d;
    }

    h1 strong {
        color: #1677ff;
    }

    header > p {
        max-width: 580px;

        margin: 22px 0 0;

        font-size: 1.08rem;
        line-height: 1.6;

        color: #687886;
    }


    /* =========================
       GRID
    ========================= */

    main {
        display: grid;

        grid-template-columns: 1fr 1fr;

        gap: 15px;
    }


    /* =========================
       CARD
    ========================= */

    .category-card {
        position: relative;

        min-height: 190px;

        padding: 27px;

        display: flex;
        flex-direction: column;
        align-items: flex-start;
        justify-content: space-between;

        text-align: left;

        border: 1px solid #e0e7ed;
        border-radius: 26px;

        background: rgba(255, 255, 255, 0.94);

        box-shadow:
            0 2px 5px rgba(25, 50, 75, 0.04),
            0 12px 30px rgba(25, 50, 75, 0.06);

        cursor: pointer;

        overflow: hidden;

        transition:
            transform 0.22s ease,
            box-shadow 0.22s ease,
            border-color 0.22s ease;
    }


    .category-card::before {
        content: "";

        position: absolute;

        width: 150px;
        height: 150px;

        right: -65px;
        bottom: -70px;

        border-radius: 50%;

        opacity: 0.08;

        transition: transform 0.3s ease;
    }


    .category-card:hover {
        transform: translateY(-4px);

        box-shadow:
            0 5px 10px rgba(25, 50, 75, 0.05),
            0 18px 40px rgba(25, 50, 75, 0.10);

        border-color: #d2dce4;
    }

    .category-card:hover::before {
        transform: scale(1.35);
    }

    .category-card:active {
        transform: translateY(-1px);
    }


    /* =========================
       CORES
    ========================= */

    .turismo {
        --accent: #2775e8;
    }

    .roteiros {
        --accent: #0ab889;
    }

    .gastronomia {
        --accent: #db983e;
    }

    .hospedagem {
        --accent: #a84de8;
    }

    .eventos {
        --accent: #ed4861;
    }

    .transporte {
        --accent: #1385e8;
    }

    .category-card::before {
        background: var(--accent);
    }


    /* =========================
       ÍCONE
    ========================= */

    .icon-container {
        width: 56px;
        height: 56px;

        display: flex;
        align-items: center;
        justify-content: center;

        border-radius: 17px;

        background: color-mix(
            in srgb,
            var(--accent) 11%,
            white
        );

        color: var(--accent);

        transition:
            transform 0.22s ease,
            background-color 0.22s ease;
    }

    .category-card:hover .icon-container {
        transform: scale(1.06);
    }

    .icon-container svg {
        width: 29px;
        height: 29px;
    }


    /* =========================
       TEXTO
    ========================= */

    .card-text {
        position: relative;
        z-index: 1;

        margin-top: 22px;
    }

    .card-text h2 {
        margin: 0 0 7px;

        font-size: 1.25rem;
        font-weight: 750;

        letter-spacing: -0.02em;

        color: #1a2d3d;
    }

    .card-text p {
        max-width: 260px;

        margin: 0;

        font-size: 0.88rem;
        line-height: 1.45;

        color: #71808c;
    }


    /* =========================
       SETA
    ========================= */

    .arrow {
        position: absolute;

        right: 23px;
        bottom: 20px;

        display: flex;
        align-items: center;
        justify-content: center;

        width: 32px;
        height: 32px;

        border-radius: 50%;

        background: #f1f4f7;

        color: #667681;

        font-size: 1rem;

        transition:
            transform 0.22s ease,
            background-color 0.22s ease,
            color 0.22s ease;
    }

    .category-card:hover .arrow {
        transform: translateX(3px);

        background: var(--accent);
        color: white;
    }


    /* =========================
       MOBILE
    ========================= */

    @media (max-width: 650px) {

        section {
            width: calc(100% - 28px);

            padding-top: 82px;
            padding-bottom: 30px;
        }


        header {
            margin-bottom: 30px;
        }

        h1 {
            font-size: clamp(2.5rem, 13vw, 3.4rem);
        }

        header > p {
            font-size: 0.98rem;
            line-height: 1.5;
        }


        main {
            grid-template-columns: 1fr;

            gap: 12px;
        }


        .category-card {
            min-height: 145px;

            padding: 21px;

            border-radius: 21px;
        }


        .icon-container {
            width: 50px;
            height: 50px;

            border-radius: 15px;
        }

        .icon-container svg {
            width: 26px;
            height: 26px;
        }


        .card-text {
            margin-top: 15px;
        }

        .card-text h2 {
            font-size: 1.12rem;
        }

        .card-text p {
            font-size: 0.83rem;
            max-width: 80%;
        }


        .arrow {
            right: 18px;
            bottom: 18px;
        }

    }


    /* =========================
       ACESSIBILIDADE
    ========================= */

    @media (prefers-reduced-motion: reduce) {

        .category-card,
        .category-card::before,
        .icon-container,
        .arrow {
            transition: none;
        }

    }

</style>-->
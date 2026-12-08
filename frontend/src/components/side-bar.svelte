<script>

    import { fly } from "svelte/transition";
    let { close, opcao_escolhida  } = $props();


</script>

<section transition:fly={{ x: -300, duration: 200}}>

    <button title="close-button" class="close-button" onclick={close}>
        <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-x preview-icon"><path d="M18 6 6 18"/><path d="m6 6 12 12"/></svg>

    </button>

   <svg class="hearth-icon" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1" stroke-linecap="round" stroke-linejoin="round"><path d="M2 9.5a5.5 5.5 0 0 1 9.591-3.676.56.56 0 0 0 .818 0A5.49 5.49 0 0 1 22 9.5c0 2.29-1.5 4-3 5.5l-5.492 5.313a2 2 0 0 1-3 .019L5 15c-1.5-1.5-3-3.2-3-5.5"/></svg>

    <h2>GUIA FLORIPA</h2>

<hr>

  <button class="side-bar-option" onclick={() => { opcao_escolhida("home"); close() }}>Home</button>

  <button class="side-bar-option" onclick={() => { opcao_escolhida("praias"); close() } }>Praias</button>
 
  <button class="side-bar-option" onclick={() => { opcao_escolhida("parques"); close() } }>Parques</button>
 
  <button class="side-bar-option" onclick={() => { opcao_escolhida("historicos"); close() } }>Históricos</button>

  <button class="side-bar-option" onclick={() => { opcao_escolhida("trilhas"); close() } }>Trilhas</button>
 
  <button class="side-bar-option" onclick={() => { opcao_escolhida("gastronomia"); close() } }>Gastronomia</button>
 
  <button class="side-bar-option" onclick={() => { opcao_escolhida("hospedagem"); close() } }>Hospedagens</button>
  
  <hr>

  <button onclick={() => {
    
            let cadastrado = !!localStorage.getItem("access_token");
                
                    if (cadastrado) {
                        opcao_escolhida("favoritos"); close() 
                        
                    } else {
                        alert("Faça login para ver seus favoritos.");
                    }
                }
            } 
            
            class="side-bar-option">Favoritos</button>
 
  <!--<button onclick={close} class="side-bar-option">Configurações</button>-->
 
  <button onclick={() => { opcao_escolhida("sobre"); close() }} class="side-bar-option">Sobre o Guia</button>


</section>

  
  
  
<style>

.hearth-icon {
    color: white;
    width: 110px;
    height: 110px;
    margin-bottom: -10px;
    flex-shrink: 0;
}

h2 {
    color: white;
    font-weight: 600;
   
}

section {

    position: fixed;
    top: 0;
    left: 0;
    width: 100px;
    height: 100vh;
    width: 100%;
    overscroll-behavior: contain;
    overflow-y: auto;
    min-width: fit-content;
    display: flex;
    align-items: center;
    flex-direction: column;
    gap: 20px;
    padding-top: 60px;
    padding-bottom: 90px;
    max-width: 300px;
    background-color: #01274b;
    
}
/*===================================================================================   
=== AJUDA DA IA PARA TIRAR A APARÊNCIA DA BARRA DE ROLAGEM EM DIFERENTES NAVEGADORES: 
====================================================================================*/

section {
    overflow-y: auto;
    scrollbar-width: thin;
    scrollbar-color: rgba(255, 255, 255, 0.15) transparent;
}

section::-webkit-scrollbar {
    width: 4px;
}

section::-webkit-scrollbar-track {
    background: transparent;
}

section::-webkit-scrollbar-thumb {
    background: rgba(255, 255, 255, 0.2);
    border-radius: 10px;
}
/*===================================================================================   
====================================================================================*/

  .close-button {

    position: absolute;
    background-color: transparent;
    color: rgb(215, 215, 224);
    border: 0px;
    top: 14px;
    right: 14px;
    z-index: 2;
    font-size: 24px;
    
    
  }

  .side-bar-option {
    flex-shrink: 0;

    width: 90%;
    height: 40px;
    border: 0px;
    background-color: transparent;
    color: rgb(255, 255, 255);
    font-size: 1rem;
    

  }

  hr {
    width: 68%;
    color: rgb(69, 85, 121);
  }

</style>

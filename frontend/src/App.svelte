<script>
  import Home from "./components/home.svelte";
  import SideBar from "./components/side-bar.svelte";
  import Feed from "./components/feed.svelte";
  import Cadastro from "./components/cadastro.svelte";
  import Entrar from "./components/entrar.svelte";
  import Profile from "./components/profile.svelte";
  
  let open_sidebar = $state(false)
  let current_section = $state("home")

  let cadastrado = $state(!!localStorage.getItem("access_token"));

    $effect(() => {
        function atualizar_login() {
            cadastrado = !!localStorage.getItem("access_token");
            if (!cadastrado) {
                menu_perfil = false;
            }
        }
        
      window.addEventListener("storage", atualizar_login);
      window.addEventListener("login-atualizado", atualizar_login);
      
    return () => {
          window.removeEventListener("storage", atualizar_login);
          window.removeEventListener("login-atualizado", atualizar_login);
      };
    });

  
  let menu_cadastrar = $state(false)
  let menu_entrar = $state(false)
  let menu_perfil = $state(false)

</script>


{#if  menu_cadastrar === true} 

<Cadastro fechar_menu={() => menu_cadastrar = false}/>

{/if}


{#if  menu_entrar === true} 

<Entrar fechar_menu={() => menu_entrar = false}/>

{/if}

{#if  menu_perfil === true} 

<Profile fechar_menu={() => menu_perfil = false}/>

{/if}



{#if current_section === "home"} 

<Home opcao_escolhida={(section) => (current_section = section)}/>

{:else}

<Feed current_section={current_section}/>


{/if}



<div class="faixa-topo">

<button title="open sidebar" onclick={() => (open_sidebar = true)}>

  <svg xmlns="http://www.w3.org/2000/svg" width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-menu preview-icon"><path d="M4 5h16"/><path d="M4 12h16"/><path d="M4 19h16"/></svg>
      
</button>
 

{#if current_section === "home"}

<svg class="floripa-coracao" xmlns="http://www.w3.org/2000/svg" width="25" height="25" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"><path d="M2 9.5a5.5 5.5 0 0 1 9.591-3.676.56.56 0 0 0 .818 0A5.49 5.49 0 0 1 22 9.5c0 2.29-1.5 4-3 5.5l-5.492 5.313a2 2 0 0 1-3 .019L5 15c-1.5-1.5-3-3.2-3-5.5"/></svg>

<p>Floripa</p>

{:else if  current_section === "praias"}

<p>Praias</p>

{:else if  current_section === "parques"}

<p>Parques</p>

{:else if  current_section === "historicos"}

<p>Hístoricos</p>

{:else if  current_section === "trilhas"}

<p>Trilhas</p>

{:else if  current_section === "gastronomia"}

<p>Gastronomia</p>

{:else if  current_section === "hospedagem"}

<p>Hospedagem</p>

{:else if  current_section === "favoritos"}

<p>Favoritos</p>

{/if}


    {#if cadastrado === true} 
        <button  onclick={() => menu_perfil = true }>
        <svg class="profile-icon" xmlns="http://www.w3.org/2000/svg" width="34" height="34" fill="currentColor" viewBox="0 0 16 16">
              <path d="M11 6a3 3 0 1 1-6 0 3 3 0 0 1 6 0"/>
              <path fill-rule="evenodd" d="M0 8a8 8 0 1 1 16 0A8 8 0 0 1 0 8m8-7a7 7 0 0 0-5.468 11.37C3.242 11.226 4.805 10 8 10s4.757 1.225 5.468 2.37A7 7 0 0 0 8 1"/>
        </svg>
        </button>


    {:else}

        <div class="profile-buttons">
          <button class="log-in-button" onclick={() => menu_entrar = true }>log in</button>
          <button class="sign-up-button" onclick={() => menu_cadastrar = true}>sign up</button>
        </div>

    {/if}


</div>

{#if open_sidebar}

<SideBar
  opcao_escolhida={(section) => (current_section = section)}
  close={() => (open_sidebar = false)}/>

{/if}



<style>

.floripa-coracao {
  color: rgb(133, 133, 133);
  margin-right: 6px;
}

.profile-icon {
  position: absolute;
  top: 15px;
  right: 22px;
  color: rgb(122, 122, 122);
}

.faixa-topo {
    top: 0;
    left: 0;
    position: fixed;
    width: 100%;
    height: 60px;
    background-color: #ffffff;
    display: flex;
    justify-content: flex-start;
    padding-left: 10px;
    align-items: center;
    color: rgb(0, 0, 0);
    font-size: 26px;
    border-bottom: 1px solid rgb(200, 200, 200);
    font-weight: 400;
}

.faixa-topo > p {
    color: rgb(133, 133, 133);
    font-weight: 600;
}

button {

  border-radius: 8px;
  padding: 10px;
  padding-bottom: 6px;
  padding-top: 10px;
  background-color: transparent;
  border: 0px solid rgb(209, 209, 209);
  color: rgb(0, 0, 0);
  
}

.log-in-button {
  padding: 6px;
  border: 1px solid rgba(0, 0, 0, 0.42);
  padding-left: 10px;
  padding-right: 10px;
  font-weight: 600;
  color: rgb(115, 115, 115);
}

.sign-up-button {
  padding: 6px;
  border: 0px;
  background-color: rgb(35, 89, 181);
  color: white;
  padding-left: 10px;
  padding-right: 10px;
  font-weight: 600;
}

.profile-buttons {
  display: flex;
  flex-direction: row;
  position: absolute;
  gap: 12px;
  top: 15px;
  right: 22px;
}
</style>
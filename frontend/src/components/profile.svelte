<script>
    let email = $state('');
    let mensagem = $state('');
    let erro = $state(false);
    let carregando = $state(false);

    let { fechar_menu } = $props();

    const API_URL = import.meta.env.DEV ? "http://127.0.0.1:8000" : "";

    async function carregar_perfil() {
        const token = localStorage.getItem("access_token");

        if (!token) {
            email = "";
            return;
        }

        try {
            const resposta = await fetch(`${API_URL}/api/me`, {
                headers: {
                    Authorization: `Bearer ${token}`
                }
            });

            const dados = await resposta.json();

            if (!resposta.ok) {
                throw new Error(
                    typeof dados.detail === "string"
                        ? dados.detail
                        : "Não foi possível carregar o perfil."
                );
            }

            email = dados.email;

        } catch (error) {
            erro = true;
            mensagem = error.message || "Erro ao carregar o perfil.";
        }
    }


    $effect(() => {
        carregar_perfil();
    });

    function sair() {
        localStorage.removeItem("access_token");

        window.dispatchEvent(new Event("login-atualizado"));

        fechar_menu();
    }


    async function deletar_perfil() {
        const confirmado = confirm(
            "Tem certeza de que deseja excluir sua conta? Essa ação pode ser permanente."
        );

        if (!confirmado) return;

        mensagem = "A exclusão de contas ainda precisa ser implementada no backend.";
        erro = true;
    }
</script>


<div>
    <section>
        <button class="close_menu_button" onclick={fechar_menu}>x</button>
        
        
        <svg class="profile-icon" xmlns="http://www.w3.org/2000/svg" fill="currentColor" viewBox="0 0 16 16">
              <path d="M11 6a3 3 0 1 1-6 0 3 3 0 0 1 6 0"/>
              <path fill-rule="evenodd" d="M0 8a8 8 0 1 1 16 0A8 8 0 0 1 0 8m8-7a7 7 0 0 0-5.468 11.37C3.242 11.226 4.805 10 8 10s4.757 1.225 5.468 2.37A7 7 0 0 0 8 1"/>
        </svg>


        <h3>exemplo@gmail.com</h3>


        <button 
            class="sair_botao"  
            disabled={carregando}
              onclick={remover_perfil}
        >
            {carregando ? "Entrando..." : "Sair"}
        </button>

        <button 
            class="deletar_botao"  
            disabled={carregando}
            onclick={deletar_perfil}
        >
            {carregando ? "Entrando..." : "Deletar perfil"}
        </button>


        {#if mensagem} 
            <p style:color={erro ? "red" : "green"}>{mensagem}</p> 
        {/if}    
    </section>
</div>


<style>

.profile-icon {
    width: 100px;
    
}
  div {
    width: 100vw;
    height: 100vh;
    position: fixed;
    inset: 0;
    background-color: rgba(255, 255, 255, 0.2); 
    backdrop-filter: blur(6px);
    z-index: 9999;
  }

  section {
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    max-width: 400px; 
    width: 90%;
    aspect-ratio: 1 / 1;
    background-color: rgb(255, 255, 255);
    border: 1px solid #ccc;
    border-radius: 14px;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
    display: flex;
    flex-direction: column;
    justify-content: center;
    padding: 30px;
    box-sizing: border-box;
    
    align-items: center;
  }

  h3 {
    margin: 0px;
    margin-top: 32px;
    margin-bottom: 12px;
  }


  .sair_botao, .deletar_botao {
    margin-top: 24px;
    padding: 12px;
    background-color: rgb(181, 35, 35);
    color: white;
    border: none;
    border-radius: 8px;
    font-size: 1rem;
    font-weight: bold;
    cursor: pointer;
    transition: background 0.2s;
    width: 100%;
  }

  .deletar_botao {
    background-color: rgb(166, 166, 166);
  }

  .close_menu_button {
    width: 24px;
    aspect-ratio: 1 / 1;
    position: absolute;
    top: 14px;
    right: 14px;
    cursor: pointer;
  }
</style>

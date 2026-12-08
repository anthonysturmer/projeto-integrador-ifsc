<script>
    let email = $state('');
    let password = $state('');
    let mensagem = $state('');
    let erro = $state(false);
    let carregando = $state(false);

    let { fechar_menu } = $props();

    const API_URL = import.meta.env.VITE_API_URL ||
    (import.meta.env.DEV ? "http://127.0.0.1:8000" : "");


  async function handleLogin() {
      carregando = true;
      mensagem = "";
      erro = false;

      try {
          const resposta = await fetch(`${API_URL}/api/login`, {
              method: "POST",
              headers: { "Content-Type": "application/json" },
              body: JSON.stringify({ email, senha: password })
          });

          const dados = await resposta.json();

          if (!resposta.ok) {
              const detalhe = dados.detail;

              throw new Error(
                  typeof detalhe === "string"
                      ? detalhe
                      : "Ocorreu um erro ao entrar."
              );
          }

          localStorage.setItem("access_token", dados.access_token);
          localStorage.setItem("user_email", email);

          window.dispatchEvent(new Event("login-atualizado"));

          mensagem = "Login realizado com sucesso!";
          email = "";
          password = "";

      } catch (error) {
          erro = true;
          mensagem = error.message || "Erro ao conectar com o servidor.";
      } finally {
          carregando = false;
      }
  }

</script>


<div>
    <section>
        <button class="close_menu_button" onclick={fechar_menu}>x</button>
        <h2>Login</h2>

        <p>E-mail</p>
        <input type="email" bind:value={email} placeholder="seu@email.com" />

        <p>Senha</p>
        <input type="password" bind:value={password} placeholder="Digite sua senha" />

        <button 
            class="input_button" 
            onclick={handleLogin} 
            disabled={carregando}
        >
            {carregando ? "Entrando..." : "Entrar"}
        </button>
        
        {#if mensagem} 
            <p style:color={erro ? "red" : "green"}>{mensagem}</p> 
        {/if}    
    </section>
</div>


<style>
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
  }

  h2 {
    margin: 0 0 15px 0;
    text-align: center;
    color: #333;
    font-family: sans-serif;
  }

  p {
    margin: 10px 0 8px 0;
    font-size: 0.9rem;
    font-weight: bold;
    color: #444;
    font-family: sans-serif;
  }

  input {
    padding: 10px 12px;
    border: 1px solid #ccc;
    border-radius: 8px;
    font-size: 1rem;
    outline: none;
  }

  input:focus {
    border-color: rgb(35, 89, 181);
  }

  .input_button {
    margin-top: 40px;
    padding: 12px;
    background-color: rgb(35, 89, 181);
    color: white;
    border: none;
    border-radius: 8px;
    font-size: 1rem;
    font-weight: bold;
    cursor: pointer;
    transition: background 0.2s;
  }

  .input_button:disabled {
    opacity: 0.6;
    cursor: not-allowed;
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

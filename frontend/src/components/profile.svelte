<script>
    let email = $state(
        localStorage.getItem("user_email") || ""
    );

    let { fechar_menu } = $props();

    function sair() {
        localStorage.removeItem("access_token");
        localStorage.removeItem("user_email");

        window.dispatchEvent(new Event("login-atualizado"));
        fechar_menu();
    }
</script>

<div>
    <section>
        <button class="close_menu_button" onclick={fechar_menu}>x</button>
        
        <svg class="profile-icon" xmlns="http://www.w3.org/2000/svg" fill="currentColor" viewBox="0 0 16 16">
              <path d="M11 6a3 3 0 1 1-6 0 3 3 0 0 1 6 0"/>
              <path fill-rule="evenodd" d="M0 8a8 8 0 1 1 16 0A8 8 0 0 1 0 8m8-7a7 7 0 0 0-5.468 11.37C3.242 11.226 4.805 10 8 10s4.757 1.225 5.468 2.37A7 7 0 0 0 8 1"/>
        </svg>

    
        {#if email}
            <h3>{email}</h3>
        {/if}

        <button 
            class="sair_botao"  
            onclick={sair}
        >
            Sair
        </button>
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
    font-size: 1.1rem;
    word-break: break-all;
    text-align: center;
  }

  .sair_botao {
    margin-top: 24px;
    padding: 12px;
    background-color: rgb(181, 35, 35);
    color: white;
    border: none;
    border-radius: 8px;
    font-size: 1.0rem;
    font-weight: bold;
    cursor: pointer;
    transition: background 0.2s;
    width: 100%;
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
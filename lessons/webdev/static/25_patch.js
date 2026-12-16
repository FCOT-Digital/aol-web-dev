Vue.createApp({
    data() {
        return {
            users: [],
        }
    },
    methods: {
        async refreshUsers() {
            const response = await fetch('/api/users');
            this.users = await response.json();
        },
        async patchUser(index) {
            const user = this.users[index];
            const user_update = {
                email: user.email,
                display_name: user.display_name,
            };
            await fetch(`/api/users/${user.id}`, {
                method: 'PATCH',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(user_update)
            });
        }
    },
    async mounted() {
        await this.refreshUsers();
    }
}).mount('body');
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
        async updateUser(index) {
            const user = this.users[index];
            const updatedUser = {
                email: user.email,
                display_name: user.display_name,
                role: user.role
            };
            await fetch(`/api/users/${user.id}`, {
                method: 'PUT',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(updatedUser)
            });
        }
    },
    async mounted() {
        await this.refreshUsers();
    }
}).mount('body');
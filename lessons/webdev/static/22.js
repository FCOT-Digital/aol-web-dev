Vue.createApp({
    data() {
        return {
            detailed_user: null,
            users: [],
        }
    },
    methods: {
        async getUserDetails(email) {
            const response = await fetch(`/api/users/${email}`);
            this.detailed_user = await response.json();
        },
        async deleteUser(email) {
            const response = await fetch(
                `/api/users/${email}`,
                {
                    method: 'DELETE'
                }
            );
            if (response.ok) {
                this.users = this.users.filter(
                    (user) => user.email !== email
                );
            }
        }
    },
    async mounted() {
        const response = await fetch('/api/users');
        this.users = await response.json();
    }
}).mount('body');
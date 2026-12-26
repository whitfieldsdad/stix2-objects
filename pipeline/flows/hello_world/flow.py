from metaflow import FlowSpec, Parameter, step


class HelloWorldFlow(FlowSpec):
    overwrite = Parameter(
        "overwrite",
        help="Accepted for consistency with the other flows (this flow doesn't write any files)",
        is_flag=True,
        default=False,
    )

    @step
    def start(self):
        self.message = "Hello World"
        self.next(self.end)

    @step
    def end(self):
        print(self.message)


if __name__ == "__main__":
    HelloWorldFlow()

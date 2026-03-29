import { JsonPipe } from '@angular/common';
import { httpResource } from '@angular/common/http';
import { ChangeDetectionStrategy, Component } from '@angular/core';

interface HelloResponse {
  message: string;
}

@Component({
  selector: 'app-api-demo',
  imports: [JsonPipe],
  templateUrl: './api-demo.html',
  styleUrl: './api-demo.scss',
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class ApiDemo {
  /** Proxied to FastAPI in dev (`proxy.conf.json`). */
  protected readonly hello = httpResource<HelloResponse>(() => '/api/hello');

  protected retry(): void {
    this.hello.reload();
  }
}
